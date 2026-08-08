from __future__ import annotations

import csv
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


SKILL_ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = SKILL_ROOT / "scripts" / "run_audit_matrix.py"
SPEC = importlib.util.spec_from_file_location("audit_matrix_runner", MODULE_PATH)
assert SPEC and SPEC.loader
RUNNER = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = RUNNER
SPEC.loader.exec_module(RUNNER)


class AuditMatrixRunnerTests(unittest.TestCase):
    def test_codex_global_permission_flags_precede_exec_subcommand(self) -> None:
        case = RUNNER.AuditCase(
            case_id="T000",
            surface_id="skill:alpha",
            logical_id="alpha",
            runtime="codex",
            prompt="Use alpha.",
            route="supported",
            test_depth="e2e",
            source_path=".agents/skills/alpha/SKILL.md",
        )
        command = RUNNER.build_command(case, allow_public_web=True)
        exec_index = command.index("exec")
        self.assertLess(command.index("--ask-for-approval"), exec_index)
        self.assertLess(command.index("--sandbox"), exec_index)
        self.assertLess(command.index("--search"), exec_index)
        self.assertEqual("--", command[-2])
        self.assertEqual(case.prompt, command[-1])

    def test_claude_prompt_precedes_variadic_tools_option(self) -> None:
        case = RUNNER.AuditCase(
            case_id="T000",
            surface_id="canonical:alpha",
            logical_id="alpha",
            runtime="claude",
            prompt="/alpha fixture",
            route="supported",
            test_depth="e2e",
            source_path=".claude/commands/alpha.md",
        )
        command = RUNNER.build_command(case, allow_public_web=True)
        self.assertLess(command.index(case.prompt), command.index("--tools"))

    def test_case_matrix_rejects_arbitrary_command_fields(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "cases.csv"
            with path.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(
                    handle,
                    fieldnames=("case_id", "surface_id", "logical_id", "runtime", "prompt", "command"),
                )
                writer.writeheader()
                writer.writerow({
                    "case_id": "T001",
                    "surface_id": "skill:alpha",
                    "logical_id": "alpha",
                    "runtime": "codex",
                    "prompt": "Run alpha.",
                    "command": "rm -rf /",
                })

            with self.assertRaisesRegex(ValueError, "command"):
                RUNNER.load_cases(path)

    def test_successful_case_appends_evidence_and_transcript(self) -> None:
        case = RUNNER.AuditCase(
            case_id="T001",
            surface_id="skill:alpha",
            logical_id="alpha",
            runtime="codex",
            prompt="Use alpha.",
            route="supported",
            test_depth="e2e",
            source_path=".agents/skills/alpha/SKILL.md",
        )
        completed = subprocess.CompletedProcess(
            args=["codex"],
            returncode=0,
            stdout='{"type":"result","message":"done"}\n',
            stderr="warning only",
        )
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            results = root / "results.jsonl"
            results.write_text(json.dumps({"run_id": "older", "surface_id": "old"}) + "\n", encoding="utf-8")
            fixture = root / "fixture"
            (fixture / "targets" / "alpha").mkdir(parents=True)
            (fixture / "targets" / "alpha" / "SKILL.md").write_text("fixture\n", encoding="utf-8")
            with patch.object(RUNNER.subprocess, "run", return_value=completed):
                record = RUNNER.run_case(
                    case,
                    workspace=root / "workspace",
                    results_path=results,
                    run_id="run-1",
                    timeout_seconds=30,
                    allow_public_web=True,
                    runtime_fixture=fixture,
                )

            lines = [json.loads(line) for line in results.read_text(encoding="utf-8").splitlines()]
            transcript = Path(record["artifact_paths"][0])
            copied_target = root / "workspace" / "skill__alpha" / "T001" / "targets" / "alpha" / "SKILL.md"
            copied_target_exists = copied_target.is_file()

        self.assertEqual(2, len(lines))
        self.assertEqual("run-1", lines[-1]["run_id"])
        self.assertEqual("live_pass", record["status"])
        self.assertEqual("e2e", record["test_depth"])
        self.assertEqual("live_external", record["evidence_level"])
        self.assertIn("done", record["actual_result"])
        self.assertNotIn("warning only", record["actual_result"])
        self.assertTrue(transcript.name.endswith("transcript.jsonl"))
        self.assertTrue(copied_target_exists)
        self.assertEqual(".agents/skills/alpha/SKILL.md", record["source_path"])
        self.assertNotIn(str(copied_target), record["artifact_paths"])

    def test_failed_process_is_recorded_without_becoming_not_run(self) -> None:
        case = RUNNER.AuditCase(
            case_id="T002",
            surface_id="canonical:alpha",
            logical_id="alpha",
            runtime="claude",
            prompt="/alpha fixture",
            route="conditional",
            test_depth="e2e",
            source_path=".claude/commands/alpha.md",
        )
        completed = subprocess.CompletedProcess(
            args=["claude"], returncode=1, stdout="", stderr="runtime failed"
        )
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            with patch.object(RUNNER.subprocess, "run", return_value=completed):
                record = RUNNER.run_case(
                    case,
                    workspace=root / "workspace",
                    results_path=root / "results.jsonl",
                    run_id="run-2",
                    timeout_seconds=30,
                    allow_public_web=False,
                )

        self.assertEqual("failed", record["status"])
        self.assertNotEqual("not_run", record["status"])
        self.assertIn("runtime failed", record["actual_result"])


if __name__ == "__main__":
    unittest.main()
