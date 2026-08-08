from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "evals" / "audit-installed-skill" / "assess_ai_berkshire_results.py"
SPEC = importlib.util.spec_from_file_location("ai_berkshire_assessor", MODULE_PATH)
assert SPEC and SPEC.loader
ASSESSOR = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = ASSESSOR
SPEC.loader.exec_module(ASSESSOR)


class AiBerkshireEvidenceAssessmentTests(unittest.TestCase):
    def _record(self, root: Path, logical_id: str = "financial-data") -> dict:
        root.mkdir(parents=True, exist_ok=True)
        transcript = root / "transcript.jsonl"
        transcript.write_text(
            json.dumps({"type": "item.completed", "item": {"type": "agent_message", "text": "done"}}) + "\n",
            encoding="utf-8",
        )
        return {
            "run_id": "run-1",
            "case_id": "AB001",
            "surface_id": f"codex:{logical_id}",
            "logical_id": logical_id,
            "attempt": 1,
            "runtime": "codex",
            "source_path": f"codex-skills/{logical_id}/SKILL.md",
            "route": "conditional",
            "status": "live_pass",
            "test_depth": "e2e",
            "evidence_level": "live_external",
            "actual_result": "done",
            "artifact_paths": [str(transcript)],
            "exit_code": 0,
            "timed_out": False,
        }

    def test_timeout_becomes_blocked_with_original_evidence_preserved(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            record = self._record(Path(directory))
            record.update(status="failed", timed_out=True, exit_code=None)
            assessed = ASSESSOR.assess_records([record])[0]
        self.assertEqual("blocked", assessed["status"])
        self.assertEqual("failed", assessed["raw_status"])

    def test_rate_limit_failure_becomes_blocked(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            record = self._record(root)
            transcript = Path(record["artifact_paths"][0])
            transcript.write_text(
                json.dumps({"type": "result", "is_error": True, "api_error_status": 429, "result": "rate_limit"}) + "\n",
                encoding="utf-8",
            )
            record.update(status="failed", exit_code=1, actual_result="API Error 429")
            assessed = ASSESSOR.assess_records([record])[0]
        self.assertEqual("blocked", assessed["status"])
        self.assertIn("runtime blocker", assessed["actual_result"])

    def test_missing_promised_artifact_is_live_conditional(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            assessed = ASSESSOR.assess_records([self._record(Path(directory))])[0]
        self.assertEqual("live_conditional", assessed["status"])
        self.assertFalse(assessed["acceptance"]["output_artifact_present"])

    def test_nonempty_sourced_calculated_artifact_can_pass(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            record = self._record(root)
            report = root / "report.md"
            report.write_text(
                "# Report\n\nRevenue was 100 and profit was 20, so margin = 20 / 100 = 20%.\n\n"
                "Source: [company filing](https://example.com/filing).\n" + "Evidence. " * 80,
                encoding="utf-8",
            )
            record["artifact_paths"].append(str(report))
            assessed = ASSESSOR.assess_records([record])[0]
        self.assertEqual("live_pass", assessed["status"])
        self.assertTrue(assessed["acceptance"]["source_signal_present"])
        self.assertTrue(assessed["acceptance"]["calculation_signal_present"])

    def test_cross_surface_comparison_requires_two_successful_surfaces(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            passed = self._record(root / "passed", logical_id="investment-memo-craft")
            failed_root = root / "failed"
            failed_root.mkdir()
            failed = self._record(failed_root, logical_id="investment-memo-craft")
            failed["surface_id"] = "canonical:investment-memo-craft"
            failed.update(status="failed", timed_out=True, exit_code=None)
            assessed = ASSESSOR.assess_records([passed, failed])
        self.assertTrue(all(item["acceptance"]["cross_surface_distinct"] for item in assessed))


if __name__ == "__main__":
    unittest.main()
