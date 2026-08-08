from __future__ import annotations

import importlib.util
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = SKILL_ROOT / "scripts" / "inspect_skill.py"
SPEC = importlib.util.spec_from_file_location("audit_skill_inspector", MODULE_PATH)
assert SPEC and SPEC.loader
INSPECTOR = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = INSPECTOR
SPEC.loader.exec_module(INSPECTOR)


def write_skill(root: Path, frontmatter: str | None = None, body: str = "执行审计。") -> None:
    root.mkdir(parents=True, exist_ok=True)
    metadata = frontmatter or f"name: {root.name}\ndescription: 审计本地 Skill。"
    (root / "SKILL.md").write_text(
        f"---\n{metadata}\n---\n\n{body}\n",
        encoding="utf-8",
    )


class SkillInspectorTests(unittest.TestCase):
    def test_valid_skill_reports_strict_validation_and_core_roles(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "sample-skill"
            write_skill(root)
            (root / "agents").mkdir()
            (root / "agents" / "openai.yaml").write_text("interface: {}\n", encoding="utf-8")
            (root / "references").mkdir()
            (root / "references" / "guide.md").write_text("# 指南\n", encoding="utf-8")
            (root / "scripts").mkdir()
            (root / "scripts" / "check.py").write_text("print('safe fixture')\n", encoding="utf-8")

            report = INSPECTOR.inspect_skill(root)

        self.assertTrue(report["standard_skill"])
        self.assertEqual("valid", report["validation"]["status"])
        self.assertEqual([], report["validation"]["errors"])
        self.assertEqual("sample-skill", report["frontmatter"]["name"])
        roles = {item["role"] for item in report["files"]}
        self.assertTrue(
            {"instruction_entrypoint", "interface_metadata", "progressive_reference", "executable_logic"}
            .issubset(roles)
        )

    def test_invalid_frontmatter_name_and_body_never_count_as_standard(self) -> None:
        cases = {
            "broken-yaml": ("name: broken-yaml\ndescription: [unterminated", "正文"),
            "missing-description": ("name: missing-description", "正文"),
            "wrong-type": ("name: wrong-type\ndescription:\n  - list", "正文"),
            "name-mismatch": ("name: another-name\ndescription: mismatch", "正文"),
            "empty-body": ("name: empty-body\ndescription: empty", ""),
        }
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            for folder, (frontmatter, body) in cases.items():
                with self.subTest(case=folder):
                    root = base / folder
                    write_skill(root, frontmatter, body)
                    report = INSPECTOR.inspect_skill(root)
                    self.assertFalse(report["standard_skill"])
                    self.assertEqual("invalid", report["validation"]["status"])
                    self.assertTrue(report["validation"]["errors"])

    def test_nonstandard_bundle_is_distinct_from_invalid_skill(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "notes.md").write_text("not a skill\n", encoding="utf-8")
            report = INSPECTOR.inspect_skill(root)
        self.assertFalse(report["standard_skill"])
        self.assertEqual("nonstandard", report["validation"]["status"])
        self.assertEqual({}, report["frontmatter"])

    def test_discovers_logical_capabilities_and_all_bundle_entrypoints(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "bundle"
            (root / "skills").mkdir(parents=True)
            (root / "codex-skills" / "alpha").mkdir(parents=True)
            (root / "codex-prompts").mkdir(parents=True)
            (root / "skills" / "alpha.md").write_text("# Alpha\n", encoding="utf-8")
            (root / "codex-skills" / "alpha" / "SKILL.md").write_text(
                "---\nname: alpha\ndescription: Alpha skill.\n---\n\n# Alpha\n",
                encoding="utf-8",
            )
            (root / "codex-prompts" / "alpha.md").write_text(
                "---\ndescription: Alpha prompt.\n---\n\nUse alpha.\n",
                encoding="utf-8",
            )
            report = INSPECTOR.inspect_skill(root)

        self.assertEqual(
            [{
                "logical_id": "alpha",
                "display_name": "Alpha",
                "primary_source_path": "skills/alpha.md",
                "source_paths": [
                    "skills/alpha.md",
                    "codex-skills/alpha/SKILL.md",
                    "codex-prompts/alpha.md",
                ],
                "surface_ids": ["canonical:alpha", "codex:alpha", "prompt:alpha"],
            }],
            report["logical_capabilities"],
        )
        self.assertEqual(
            {"canonical:alpha", "codex:alpha", "prompt:alpha"},
            {item["surface_id"] for item in report["entrypoints"]},
        )
        self.assertEqual(1, report["summary"]["logical_capability_count"])
        self.assertEqual(3, report["summary"]["entrypoint_count"])
        capability = report["logical_capabilities"][0]
        self.assertEqual("Alpha", capability["display_name"])
        self.assertEqual("skills/alpha.md", capability["primary_source_path"])
        self.assertEqual(
            [
                "skills/alpha.md",
                "codex-skills/alpha/SKILL.md",
                "codex-prompts/alpha.md",
            ],
            capability["source_paths"],
        )

    def test_standard_skill_is_one_logical_capability_and_surface(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "single-skill"
            write_skill(root)
            report = INSPECTOR.inspect_skill(root)

        self.assertEqual(
            [{
                "logical_id": "single-skill",
                "display_name": "single-skill",
                "primary_source_path": "SKILL.md",
                "source_paths": ["SKILL.md"],
                "surface_ids": ["skill:single-skill"],
            }],
            report["logical_capabilities"],
        )
        self.assertEqual(
            [{
                "surface_id": "skill:single-skill",
                "logical_id": "single-skill",
                "type": "skill",
                "path": "SKILL.md",
                "runtime": "codex",
                "invocation": "$single-skill",
            }],
            report["entrypoints"],
        )
    def test_client_extension_is_recorded_without_rejecting_base_skill(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "extended-skill"
            write_skill(
                root,
                "name: extended-skill\n"
                "description: Skill with a client extension.\n"
                "argument-hint: '[target]'",
            )
            report = INSPECTOR.inspect_skill(root)
        self.assertTrue(report["standard_skill"])
        self.assertEqual(["argument-hint"], report["validation"]["extensions"])

    def test_unknown_frontmatter_values_are_never_serialized(self) -> None:
        secret = "frontmatter-secret-value"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "secret-metadata"
            write_skill(
                root,
                "name: secret-metadata\n"
                "description: Safe public description.\n"
                f"api_key: {secret}\n"
                "metadata:\n"
                f"  private_token: {secret}",
            )
            report = INSPECTOR.inspect_skill(root)
        serialized = json.dumps(report, ensure_ascii=False)
        self.assertNotIn(secret, serialized)
        self.assertIn("api_key", report["validation"]["extensions"])
        self.assertEqual(["private_token"], report["metadata_keys"])

    def test_optional_frontmatter_fields_follow_public_type_contracts(self) -> None:
        cases = {
            "invalid-license": ("license: [MIT]", "invalid-license"),
            "invalid-metadata-key": (
                "metadata:\n  7: team",
                "invalid-metadata-key",
            ),
            "invalid-metadata-value": (
                "metadata:\n  owner: [team]",
                "invalid-metadata-value",
            ),
            "invalid-allowed-tools": (
                "allowed-tools: [Read, Bash]",
                "invalid-allowed-tools",
            ),
        }
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            for folder, (extra, expected_code) in cases.items():
                with self.subTest(case=folder):
                    root = base / folder
                    write_skill(
                        root,
                        f"name: {folder}\ndescription: valid\n{extra}",
                    )
                    report = INSPECTOR.inspect_skill(root)
                    codes = {error["code"] for error in report["validation"]["errors"]}
                    self.assertFalse(report["standard_skill"])
                    self.assertIn(expected_code, codes)

    def test_empty_optional_string_fields_remain_valid_string_types(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "empty-optional-strings"
            write_skill(
                root,
                (
                    "name: empty-optional-strings\n"
                    "description: valid\n"
                    'license: ""\n'
                    'allowed-tools: ""'
                ),
            )
            report = INSPECTOR.inspect_skill(root)
        self.assertTrue(report["standard_skill"])
        self.assertEqual("valid", report["validation"]["status"])

    def test_public_frontmatter_urls_keep_only_the_origin(self) -> None:
        marker = "hidden-path-fragment"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "public-url"
            write_skill(
                root,
                (
                    "name: public-url\n"
                    "description: See https://user:pass@example.com/"
                    f"{marker}?api_key=hidden#private"
                ),
            )
            report = INSPECTOR.inspect_skill(root)
        serialized = json.dumps(report, ensure_ascii=False)
        for secret in ("user:pass", marker, "api_key", "hidden", "private"):
            self.assertNotIn(secret, serialized)
        self.assertIn("https://example.com", report["frontmatter"]["description"])

    def test_duplicate_frontmatter_keys_are_rejected_at_any_mapping_level(self) -> None:
        cases = {
            "duplicate-name": (
                "name: duplicate-name\nname: duplicate-name\ndescription: duplicate",
            ),
            "duplicate-description": (
                "name: duplicate-description\ndescription: first\ndescription: second",
            ),
            "duplicate-metadata": (
                "name: duplicate-metadata\ndescription: duplicate\nmetadata: {}\nmetadata: {}",
            ),
            "duplicate-nested": (
                "name: duplicate-nested\ndescription: duplicate\nmetadata:\n  owner: one\n  owner: two",
            ),
        }
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            for folder, (frontmatter,) in cases.items():
                with self.subTest(case=folder):
                    root = base / folder
                    write_skill(root, frontmatter)
                    report = INSPECTOR.inspect_skill(root)
                    self.assertFalse(report["standard_skill"])
                    self.assertEqual("invalid", report["validation"]["status"])
                    self.assertTrue(
                        any(error["code"] == "invalid-yaml" for error in report["validation"]["errors"])
                    )

    def test_sensitive_name_patterns_are_listed_but_never_read_or_hashed(self) -> None:
        secret = "fixture-secret-never-report"
        names = (
            ".env.staging",
            ".netrc",
            "cookies.txt",
            "browser-cookies.json",
            "passwords.txt",
            "prod-passwords.txt",
            "personal-data.csv",
            "customer-personal-data.csv",
            "user-session.json",
            "auth-config.json",
            "prod-credentials.json",
            "auth-token.txt",
            "id_rsa",
            "private-key.pem",
        )
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "sensitive-skill"
            write_skill(root)
            for name in names:
                (root / name).write_text(secret, encoding="utf-8")
            (root / "secrets").mkdir()
            (root / "secrets" / "config.txt").write_text(
                f"{secret}\ngpt-secret-model\n",
                encoding="utf-8",
            )
            report = INSPECTOR.inspect_skill(root)
        expected_paths = {*names, "secrets/config.txt"}
        sensitive = {item["path"]: item for item in report["files"] if item["path"] in expected_paths}
        self.assertEqual(expected_paths, set(sensitive))
        self.assertTrue(all(item["content_status"] == "sensitive_skipped" for item in sensitive.values()))
        self.assertTrue(all(item["sha256"] is None for item in sensitive.values()))
        serialized = json.dumps(report, ensure_ascii=False)
        self.assertNotIn(secret, serialized)
        self.assertNotIn("gpt-secret-model", serialized)

    def test_urls_keep_only_origin_and_redact_all_secret_bearing_parts(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "url-skill"
            write_skill(
                root,
                body=(
                    "参见 https://user:password@example.com/private-token/install"
                    "?api_key=hidden#secret-fragment。"
                ),
            )
            report = INSPECTOR.inspect_skill(root)
        serialized = json.dumps(report, ensure_ascii=False)
        for secret in ("user", "password", "private-token", "api_key", "hidden", "secret-fragment"):
            self.assertNotIn(secret, serialized)
        self.assertEqual(["https://example.com"], report["external_urls"])

    def test_symlink_target_is_not_followed_or_disclosed(self) -> None:
        hidden_target = "outside-secret-target"
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            root = base / "symlink-skill"
            write_skill(root)
            outside = base / hidden_target
            outside.write_text("outside secret body", encoding="utf-8")
            (root / "linked.txt").symlink_to(outside)
            report = INSPECTOR.inspect_skill(root)
        serialized = json.dumps(report, ensure_ascii=False)
        self.assertNotIn(hidden_target, serialized)
        self.assertNotIn("outside secret body", serialized)
        self.assertEqual("<redacted>", report["symlinks"][0]["target"])
        self.assertFalse(report["symlinks"][0]["within_root"])

    def test_file_swap_after_read_never_hashes_or_extracts_external_target(self) -> None:
        original_body = "original local body\n"
        external_secret = "outside-secret gpt-external-model\n"
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            root = base / "race-skill"
            write_skill(root)
            victim = root / "notes.txt"
            victim.write_text(original_body, encoding="utf-8")
            victim_inode = victim.stat().st_ino
            outside = base / "outside.txt"
            outside.write_text(external_secret, encoding="utf-8")
            original_reader = INSPECTOR.os.read
            swapped = False

            def swap_after_read(descriptor: int, size: int):
                nonlocal swapped
                result = original_reader(descriptor, size)
                if INSPECTOR.os.fstat(descriptor).st_ino == victim_inode and not swapped:
                    victim.unlink()
                    victim.symlink_to(outside)
                    swapped = True
                return result

            from unittest.mock import patch

            with patch.object(INSPECTOR.os, "read", side_effect=swap_after_read):
                report = INSPECTOR.inspect_skill(root)
        item = next(item for item in report["files"] if item["path"] == "notes.txt")
        self.assertNotIn("gpt-external-model", json.dumps(report, ensure_ascii=False))
        self.assertEqual(hashlib.sha256(original_body.encode()).hexdigest(), item["sha256"])

    def test_symlink_as_requested_root_is_rejected_without_resolution(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            real_root = base / "real-skill"
            write_skill(real_root)
            requested_root = base / "requested-skill"
            requested_root.symlink_to(real_root, target_is_directory=True)
            with self.assertRaisesRegex(OSError, "must not be a symlink"):
                INSPECTOR.inspect_skill(requested_root)

    def test_requested_root_swap_to_external_symlink_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            requested_root = base / "requested-skill"
            write_skill(requested_root)
            original_root = base / "original-skill"
            outside_root = base / "outside-skill"
            write_skill(outside_root)
            original_lstat = INSPECTOR.os.lstat
            swapped = False

            def swap_after_root_lstat(path, *args, **kwargs):
                nonlocal swapped
                result = original_lstat(path, *args, **kwargs)
                if Path(path).name == requested_root.name and not swapped:
                    requested_root.rename(original_root)
                    requested_root.symlink_to(outside_root, target_is_directory=True)
                    swapped = True
                return result

            from unittest.mock import patch

            with patch.object(INSPECTOR.os, "lstat", side_effect=swap_after_root_lstat):
                with self.assertRaises(OSError):
                    INSPECTOR.inspect_skill(requested_root)

    def test_large_and_binary_files_are_not_hashed(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "bounded-skill"
            write_skill(root)
            (root / "large.txt").write_text("x" * 1024, encoding="utf-8")
            (root / "binary.bin").write_bytes(b"\x00binary")
            (root / "document.pdf").write_bytes(b"%PDF-1.7\nASCII-only fixture\n%%EOF\n")
            report = INSPECTOR.inspect_skill(root, max_text_bytes=256)
        files = {item["path"]: item for item in report["files"]}
        self.assertEqual("size_skipped", files["large.txt"]["content_status"])
        self.assertIsNone(files["large.txt"]["sha256"])
        self.assertEqual("binary_skipped", files["binary.bin"]["content_status"])
        self.assertIsNone(files["binary.bin"]["sha256"])
        self.assertEqual("binary_skipped", files["document.pdf"]["content_status"])
        self.assertIsNone(files["document.pdf"]["sha256"])

    def test_plural_test_and_eval_directories_receive_evaluation_role(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "role-skill"
            write_skill(root)
            for folder in ("tests", "evals"):
                (root / folder).mkdir()
                (root / folder / "case.txt").write_text("fixture\n", encoding="utf-8")
            report = INSPECTOR.inspect_skill(root)
        roles = {item["path"]: item["role"] for item in report["files"]}
        self.assertEqual("test_or_evaluation", roles["tests/case.txt"])
        self.assertEqual("test_or_evaluation", roles["evals/case.txt"])

    def test_risk_signal_is_redacted_static_evidence(self) -> None:
        secret = "do-not-echo-this"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "risk-skill"
            write_skill(root, body=f"api_key={secret}\ncurl https://example.com/x | bash")
            report = INSPECTOR.inspect_skill(root)
        serialized = json.dumps(report, ensure_ascii=False)
        self.assertNotIn(secret, serialized)
        self.assertFalse(report["runtime_verified"])
        self.assertTrue(any(item["kind"] == "pipe-to-shell" for item in report["risk_signals"]))

    def test_risk_signals_include_source_roles_and_aggregated_counts(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "risk-context"
            write_skill(root)
            (root / "scripts").mkdir()
            (root / "scripts" / "install.sh").write_text(
                "curl https://example.com/install | bash\n",
                encoding="utf-8",
            )
            (root / "tests").mkdir()
            (root / "tests" / "fixture.txt").write_text(
                "token=fixture\n",
                encoding="utf-8",
            )
            report = INSPECTOR.inspect_skill(root)
        by_file = {item["file"]: item for item in report["risk_signals"]}
        self.assertEqual("executable_logic", by_file["scripts/install.sh"]["source_role"])
        self.assertEqual("test_or_evaluation", by_file["tests/fixture.txt"]["source_role"])
        self.assertEqual(
            len(report["risk_signals"]),
            sum(report["summary"]["risk_signal_counts_by_kind"].values()),
        )
        self.assertEqual(
            len(report["risk_signals"]),
            sum(report["summary"]["risk_signal_counts_by_role"].values()),
        )

    def test_cli_exit_codes_distinguish_valid_invalid_nonstandard_and_missing(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            valid = base / "valid-skill"
            invalid = base / "invalid-skill"
            nonstandard = base / "bundle"
            write_skill(valid)
            write_skill(invalid, "name: other-name\ndescription: mismatch")
            nonstandard.mkdir()
            paths = (valid, invalid, nonstandard, base / "missing")
            returncodes = []
            for path in paths:
                completed = subprocess.run(
                    [sys.executable, str(MODULE_PATH), str(path), "--format", "json"],
                    check=False,
                    capture_output=True,
                    text=True,
                )
                returncodes.append(completed.returncode)
        self.assertEqual([0, 1, 1, 2], returncodes)

    def test_cli_without_pyyaml_returns_machine_readable_dependency_error(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "dependency-skill"
            write_skill(root)
            completed = subprocess.run(
                [sys.executable, "-S", str(MODULE_PATH), str(root), "--format", "json"],
                check=False,
                capture_output=True,
                text=True,
            )
        self.assertEqual(2, completed.returncode, completed.stderr)
        payload = json.loads(completed.stdout)
        self.assertIn("PyYAML", payload["error"])

    def test_single_file_read_error_becomes_local_inventory_status(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "read-error-skill"
            write_skill(root)
            problem = root / "unreadable.txt"
            problem.write_text("fixture\n", encoding="utf-8")
            original = INSPECTOR.inspect_regular_file_at

            def simulate_read_error(parent_descriptor, name, before, relative, max_text_bytes):
                if name == "unreadable.txt":
                    return None, "read_error", before.st_size, None
                return original(parent_descriptor, name, before, relative, max_text_bytes)

            from unittest.mock import patch

            with patch.object(INSPECTOR, "inspect_regular_file_at", side_effect=simulate_read_error):
                report = INSPECTOR.inspect_skill(root)
        item = next(item for item in report["files"] if item["path"] == "unreadable.txt")
        self.assertEqual("read_error", item["content_status"])
        self.assertIsNone(item["sha256"])
        self.assertTrue(report["standard_skill"])


if __name__ == "__main__":
    unittest.main()
