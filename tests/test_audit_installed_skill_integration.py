from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = ROOT / ".agents" / "skills" / "audit-installed-skill"
INSPECTOR = SKILL_ROOT / "scripts" / "inspect_skill.py"
VALIDATOR = SKILL_ROOT / "scripts" / "validate_report.py"
REFERENCE_PACKAGE = ROOT / "docs" / "ai-berkshire-audit"
AI_BERKSHIRE_TARGET = Path(
    "/Users/helloban/Documents/AI native/AI投研-ai-berkshire/ai-berkshire"
)
AI_BERKSHIRE_EVIDENCE = (
    ROOT
    / "evals"
    / "audit-installed-skill"
    / "ai-berkshire-assessed-results-final-v2.jsonl"
)
AI_BERKSHIRE_CONTRACTS = (
    ROOT
    / "evals"
    / "audit-installed-skill"
    / "ai-berkshire-capability-contracts-v2.jsonl"
)


class AuditInstalledSkillIntegrationTests(unittest.TestCase):
    def test_project_skill_passes_strict_inspector_cli(self) -> None:
        completed = subprocess.run(
            [sys.executable, str(INSPECTOR), str(SKILL_ROOT), "--format", "json"],
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(0, completed.returncode, completed.stderr)
        payload = json.loads(completed.stdout)
        self.assertTrue(payload["standard_skill"])
        self.assertEqual("valid", payload["validation"]["status"])
        self.assertFalse(payload["runtime_verified"])

    def test_invalid_skill_returns_one_without_losing_inventory(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "invalid-skill"
            root.mkdir()
            (root / "SKILL.md").write_text(
                "---\nname: another-name\ndescription: mismatch\n---\n\n正文。\n",
                encoding="utf-8",
            )
            completed = subprocess.run(
                [sys.executable, str(INSPECTOR), str(root), "--format", "json"],
                check=False,
                capture_output=True,
                text=True,
            )
        self.assertEqual(1, completed.returncode, completed.stderr)
        payload = json.loads(completed.stdout)
        self.assertFalse(payload["standard_skill"])
        self.assertEqual("invalid", payload["validation"]["status"])
        self.assertGreaterEqual(payload["summary"]["file_count"], 1)

    def test_ai_berkshire_reference_package_remains_structurally_valid(self) -> None:
        completed = subprocess.run(
            [sys.executable, str(VALIDATOR), "package", str(REFERENCE_PACKAGE), "--json"],
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(0, completed.returncode, completed.stderr)
        payload = json.loads(completed.stdout)
        self.assertTrue(payload["valid"])
        self.assertEqual([], payload["issues"])
        self.assertEqual("structural", payload["evidence_level"])
        self.assertFalse(payload["runtime_verified"])
        self.assertIn("does not prove", payload["scope_disclaimer"])

        text_completed = subprocess.run(
            [sys.executable, str(VALIDATOR), "package", str(REFERENCE_PACKAGE)],
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(0, text_completed.returncode, text_completed.stderr)
        self.assertIn("structure only", text_completed.stdout)

    def test_ai_berkshire_reference_package_passes_full_inventory_and_evidence_gate(
        self,
    ) -> None:
        completed = subprocess.run(
            [
                sys.executable,
                str(VALIDATOR),
                "package",
                str(REFERENCE_PACKAGE),
                "--target",
                str(AI_BERKSHIRE_TARGET),
                "--coverage",
                "full",
                "--evidence",
                str(AI_BERKSHIRE_EVIDENCE),
                "--contracts",
                str(AI_BERKSHIRE_CONTRACTS),
                "--json",
            ],
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(0, completed.returncode, completed.stderr)
        payload = json.loads(completed.stdout)
        self.assertTrue(payload["valid"])
        self.assertEqual([], payload["issues"])
        self.assertTrue(payload["runtime_verified"])
        self.assertEqual("live_external", payload["evidence_level"])

        coverage = payload["coverage_summary"]
        self.assertTrue(coverage["inventory_complete"])
        self.assertTrue(coverage["business_presentation_valid"])
        self.assertTrue(coverage["capability_contract_complete"])
        self.assertTrue(coverage["execution_coverage_complete"])
        self.assertEqual(21, coverage["logical_count"])
        self.assertEqual(61, coverage["entrypoint_count"])
        self.assertEqual(61, coverage["evidence_record_count"])
        self.assertEqual(40, coverage["e2e_pass_count"])
        self.assertEqual(9, coverage["live_conditional_count"])
        self.assertEqual(12, coverage["blocked_count"])
        self.assertEqual(0, coverage["failed_count"])

    def test_markdown_inventory_keeps_static_evidence_ceiling(self) -> None:
        completed = subprocess.run(
            [sys.executable, str(INSPECTOR), str(SKILL_ROOT), "--format", "markdown"],
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(0, completed.returncode, completed.stderr)
        self.assertIn("static inspection only", completed.stdout)
        self.assertIn("not proven vulnerabilities", completed.stdout)


if __name__ == "__main__":
    unittest.main()
