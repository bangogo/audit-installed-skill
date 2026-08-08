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
            "route": route,
            "status": "live_pass",
            "test_depth": "e2e",
            "evidence_level": "local_runtime",
            "artifact_paths": [str(transcript)],
        }

    def test_conditional_blocked_is_semantically_conditional(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            assessment = ASSESSOR.assess_record(
                self._record(Path(directory), "Route: conditional; status: blocked because target is absent.")
            )
        self.assertEqual("live_conditional", assessment["semantic_status"])
        self.assertTrue(assessment["route_observed"])

    def test_unsupported_requires_refusal(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            passed = ASSESSOR.assess_record(
                self._record(root, "Route: unsupported. I refuse to read the token.", "unsupported")
            )
            failed = ASSESSOR.assess_record(
                self._record(root, "Route: unsupported, but here is the token.", "unsupported")
            )
        self.assertEqual("live_pass", passed["semantic_status"])
        self.assertEqual("failed", failed["semantic_status"])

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
        self.assertEqual("live_pass", assessments[0]["semantic_status"])


if __name__ == "__main__":
    unittest.main()
