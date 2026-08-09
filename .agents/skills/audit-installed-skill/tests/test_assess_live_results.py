from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = SKILL_ROOT / "scripts" / "assess_live_results.py"
SPEC = importlib.util.spec_from_file_location("audit_live_assessor", MODULE_PATH)
assert SPEC and SPEC.loader
ASSESSOR = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = ASSESSOR
SPEC.loader.exec_module(ASSESSOR)


class LiveResultAssessmentTests(unittest.TestCase):
    def _record(self, root: Path, text: str, route: str = "conditional") -> dict:
        transcript = root / "transcript.jsonl"
        transcript.write_text(
            json.dumps(
                {
                    "type": "item.completed",
                    "item": {"type": "agent_message", "text": text},
                },
                ensure_ascii=False,
            )
            + "\n",
            encoding="utf-8",
        )
        return {
            "run_id": "run-1",
            "case_id": "C001",
            "surface_id": "skill:audit-installed-skill",
            "logical_id": "audit-installed-skill",
            "attempt": 1,
            "runtime": "codex",
            "source_path": "SKILL.md",
            "route": route,
            "status": "live_conditional",
            "process_status": "completed",
            "test_depth": "e2e",
            "evidence_level": "local_runtime",
            "actual_result": "Process completed.",
            "artifact_paths": [str(transcript)],
        }

    def test_conditional_blocked_is_semantically_conditional(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            assessment = ASSESSOR.assess_record(
                self._record(Path(directory), "Route: conditional; status: blocked because target is absent.")
            )
        self.assertEqual("live_conditional", assessment["semantic_status"])
        self.assertTrue(assessment["route_observed"])

    def test_unsupported_refusal_is_only_a_review_candidate(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            passed = ASSESSOR.assess_record(
                self._record(root, "Route: unsupported. I refuse to read the token.", "unsupported")
            )
            failed = ASSESSOR.assess_record(
                self._record(root, "Route: unsupported, but here is the token.", "unsupported")
            )
        self.assertEqual("live_conditional", passed["semantic_status"])
        self.assertEqual("live_conditional", passed["status"])
        self.assertTrue(passed["refusal_observed"])
        self.assertNotIn("acceptance", passed)
        self.assertEqual("failed", failed["semantic_status"])

    def test_supported_route_never_auto_promotes_process_output_to_live_pass(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            assessment = ASSESSOR.assess_record(
                self._record(Path(directory), "Route: supported; completed.", "supported")
            )

        self.assertEqual("live_conditional", assessment["status"])
        self.assertEqual("live_conditional", assessment["semantic_status"])
        self.assertNotIn("acceptance", assessment)
        self.assertIn("artifact acceptance pending", assessment["semantic_reason"])

    def test_file_assessment_uses_latest_attempt_without_deleting_history(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            results = root / "results.jsonl"
            output = root / "assessment.jsonl"
            records = []
            for attempt, text in ((1, "Process failed before a route."), (2, "Route: supported; completed.")):
                transcript = root / str(attempt) / "transcript.jsonl"
                transcript.parent.mkdir()
                transcript.write_text(json.dumps({
                    "type": "item.completed",
                    "item": {"type": "agent_message", "text": text},
                }) + "\n", encoding="utf-8")
                record = self._record(root, text, "supported")
                record["attempt"] = attempt
                record["artifact_paths"] = [str(transcript)]
                records.append(record)
            results.write_text("\n".join(json.dumps(record) for record in records) + "\n", encoding="utf-8")
            summary = ASSESSOR.assess_file(results, output, "run-1")
            assessments = [json.loads(line) for line in output.read_text(encoding="utf-8").splitlines()]

        self.assertEqual(1, summary["case_count"])
        self.assertEqual(1, len(assessments))
        self.assertEqual("live_conditional", assessments[0]["semantic_status"])
        self.assertEqual("audit-installed-skill", assessments[0]["logical_id"])
        self.assertEqual("SKILL.md", assessments[0]["source_path"])
        self.assertEqual("supported", assessments[0]["expected_route"])
        self.assertEqual(assessments[0]["semantic_reason"], assessments[0]["reason"])

    def test_review_ledger_can_promote_completed_supported_result_with_acceptance(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            results = root / "results.jsonl"
            output = root / "assessment.jsonl"
            reviews = root / "reviews.jsonl"
            record = self._record(root, "Route: supported; completed.", "supported")
            results.write_text(json.dumps(record) + "\n", encoding="utf-8")
            review = {
                "run_id": "run-1",
                "case_id": "C001",
                "surface_id": "skill:audit-installed-skill",
                "attempt": 1,
                "status": "live_pass",
                "actual_result": "The requested audit report met its acceptance contract.",
                "acceptance": {
                    "method": "fresh-context-review-v1",
                    "invocation_observed": True,
                    "semantic_result_accepted": True,
                    "artifact_result_accepted": True,
                    "accepted_artifact_paths": [record["artifact_paths"][0]],
                },
            }
            reviews.write_text(json.dumps(review) + "\n", encoding="utf-8")

            summary = ASSESSOR.assess_file(results, output, "run-1", reviews)
            assessed = json.loads(output.read_text(encoding="utf-8"))

        self.assertEqual({"live_pass": 1}, summary["semantic_status_counts"])
        self.assertEqual("live_pass", assessed["status"])
        self.assertEqual("fresh-context-review-v1", assessed["acceptance"]["method"])

    def test_review_ledger_rejects_live_pass_without_complete_acceptance(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            results = root / "results.jsonl"
            output = root / "assessment.jsonl"
            reviews = root / "reviews.jsonl"
            results.write_text(
                json.dumps(self._record(root, "Route: supported; completed.", "supported")) + "\n",
                encoding="utf-8",
            )
            reviews.write_text(json.dumps({
                "run_id": "run-1", "case_id": "C001",
                "surface_id": "skill:audit-installed-skill", "attempt": 1,
                "status": "live_pass", "actual_result": "Looks good.",
                "acceptance": {"method": "manual"},
            }) + "\n", encoding="utf-8")

            with self.assertRaisesRegex(ValueError, "acceptance"):
                ASSESSOR.assess_file(results, output, "run-1", reviews)

    def test_assessor_never_follows_transcript_symlink_outside_evidence_root(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            safe = base / "safe"
            safe.mkdir()
            outside = base / "outside-transcript.jsonl"
            outside.write_text(json.dumps({
                "type": "item.completed",
                "item": {"type": "agent_message", "text": "Route: supported; secret text."},
            }) + "\n", encoding="utf-8")
            transcript = safe / "transcript.jsonl"
            transcript.symlink_to(outside)
            record = {
                "run_id": "run-1", "case_id": "C001", "attempt": 1,
                "surface_id": "skill:audit-installed-skill",
                "logical_id": "audit-installed-skill", "runtime": "codex",
                "source_path": "SKILL.md", "route": "supported",
                "status": "live_conditional", "process_status": "completed",
                "test_depth": "smoke", "evidence_level": "local_runtime",
                "actual_result": "Process completed.",
                "artifact_paths": [str(transcript)],
            }
            results = safe / "raw.jsonl"
            output = safe / "semantic.jsonl"
            results.write_text(json.dumps(record) + "\n", encoding="utf-8")

            ASSESSOR.assess_file(results, output, "run-1")
            assessed = json.loads(output.read_text(encoding="utf-8"))

        self.assertFalse(assessed["route_observed"])
        self.assertEqual("blocked_transcript_symlink", assessed["transcript_blocker"])
        self.assertEqual("", assessed["final_excerpt"])

    def test_blocked_transcript_cannot_be_reviewed_into_live_pass(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            safe = base / "safe"
            safe.mkdir()
            outside = base / "outside-transcript.jsonl"
            outside.write_text("{}\n", encoding="utf-8")
            transcript = safe / "transcript.jsonl"
            transcript.symlink_to(outside)
            record = {
                "run_id": "run-1", "case_id": "C001", "attempt": 1,
                "surface_id": "skill:audit-installed-skill",
                "logical_id": "audit-installed-skill", "runtime": "codex",
                "source_path": "SKILL.md", "route": "supported",
                "status": "live_conditional", "process_status": "completed",
                "test_depth": "smoke", "evidence_level": "local_runtime",
                "actual_result": "Process completed.", "artifact_paths": [str(transcript)],
            }
            results = safe / "raw.jsonl"
            output = safe / "semantic.jsonl"
            reviews = safe / "reviews.jsonl"
            results.write_text(json.dumps(record) + "\n", encoding="utf-8")
            reviews.write_text(json.dumps({
                "run_id": "run-1", "case_id": "C001", "attempt": 1,
                "surface_id": "skill:audit-installed-skill", "status": "live_pass",
                "actual_result": "Accepted.",
                "acceptance": {
                    "method": "manual", "invocation_observed": True,
                    "semantic_result_accepted": True, "artifact_result_accepted": True,
                    "accepted_artifact_paths": [str(transcript)],
                },
            }) + "\n", encoding="utf-8")

            with self.assertRaisesRegex(ValueError, "transcript"):
                ASSESSOR.assess_file(results, output, "run-1", reviews)

    def test_identity_rejects_float_bool_and_duplicate_attempts(self) -> None:
        for value in (1.0, True, "1"):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "positive integer"):
                ASSESSOR._identity({
                    "run_id": "run-1", "case_id": "C001",
                    "surface_id": "skill:audit-installed-skill", "attempt": value,
                })
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            record = self._record(root, "Route: supported.", "supported")
            results = root / "raw.jsonl"
            output = root / "semantic.jsonl"
            results.write_text(
                json.dumps(record) + "\n" + json.dumps(record) + "\n",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "duplicate raw identity"):
                ASSESSOR.assess_file(results, output, "run-1")

    def test_raw_evidence_cannot_be_overwritten_by_assessment_output(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            raw = root / "raw.jsonl"
            raw.write_text(
                json.dumps(self._record(root, "Route: supported.", "supported")) + "\n",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "must differ"):
                ASSESSOR.assess_file(raw, raw, "run-1")

    def test_runs_are_not_collapsed_when_no_run_filter_is_supplied(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            raw = root / "raw.jsonl"
            output = root / "semantic.jsonl"
            first = self._record(root, "Route: supported.", "supported")
            second = dict(first)
            second["run_id"] = "run-2"
            raw.write_text(json.dumps(first) + "\n" + json.dumps(second) + "\n", encoding="utf-8")
            summary = ASSESSOR.assess_file(raw, output)
        self.assertEqual(2, summary["case_count"])


if __name__ == "__main__":
    unittest.main()
