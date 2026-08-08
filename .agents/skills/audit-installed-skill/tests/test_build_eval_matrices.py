from __future__ import annotations

import csv
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = SKILL_ROOT / "scripts" / "build_eval_matrices.py"
SPEC = importlib.util.spec_from_file_location("audit_matrix_builder", MODULE_PATH)
assert SPEC and SPEC.loader
BUILDER = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = BUILDER
SPEC.loader.exec_module(BUILDER)


class AuditMatrixBuilderTests(unittest.TestCase):
    def test_builds_self_and_bundle_matrices_without_command_fields(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "bundle"
            (target / "skills").mkdir(parents=True)
            (target / "codex-skills" / "alpha").mkdir(parents=True)
            (target / "codex-prompts").mkdir(parents=True)
            (target / "skills" / "alpha.md").write_text("# Alpha\n", encoding="utf-8")
            (target / "codex-skills" / "alpha" / "SKILL.md").write_text(
                "---\nname: alpha\ndescription: Alpha.\n---\n\n# Alpha\n",
                encoding="utf-8",
            )
            (target / "codex-prompts" / "alpha.md").write_text("Use alpha.\n", encoding="utf-8")
            self_cases = root / "self.csv"
            with self_cases.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=("id", "expected_route", "prompt"))
                writer.writeheader()
                writer.writerow({"id": "S001", "expected_route": "supported", "prompt": "审计 alpha"})
            self_output = root / "self-run.csv"
            target_output = root / "target-run.csv"
            self_fixture = root / "self-fixture"

            BUILDER.build_matrices(
                target=target,
                audit_skill_root=SKILL_ROOT,
                self_cases=self_cases,
                self_output=self_output,
                target_output=target_output,
                self_fixture=self_fixture,
            )

            with self_output.open(encoding="utf-8", newline="") as handle:
                self_rows = list(csv.DictReader(handle))
            with target_output.open(encoding="utf-8", newline="") as handle:
                target_rows = list(csv.DictReader(handle))
            fixture_files_exist = all(
                path.is_file()
                for path in (
                    self_fixture / "targets" / "broken-reference" / "SKILL.md",
                    self_fixture / "targets" / "sensitive" / ".env",
                    self_fixture / "targets" / "large-binary" / "assets" / "blob.bin",
                )
            )

        self.assertEqual(1, len(self_rows))
        self.assertEqual(3, len(target_rows))
        self.assertNotIn("command", self_rows[0])
        self.assertIn("is the audit target", self_rows[0]["prompt"])
        self.assertIn("one exact route value", self_rows[0]["prompt"])
        self.assertTrue(fixture_files_exist)
        self.assertEqual(
            {"canonical:alpha", "codex:alpha", "prompt:alpha"},
            {row["surface_id"] for row in target_rows},
        )
        target_by_surface = {row["surface_id"]: row for row in target_rows}
        self.assertTrue(target_by_surface["canonical:alpha"]["prompt"].startswith("/alpha "))
        self.assertTrue(target_by_surface["codex:alpha"]["prompt"].startswith("Use $alpha."))
        self.assertTrue(target_by_surface["prompt:alpha"]["prompt"].startswith("Use alpha.\n"))
        self.assertNotIn(str(target), target_by_surface["canonical:alpha"]["prompt"])


if __name__ == "__main__":
    unittest.main()
