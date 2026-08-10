from __future__ import annotations

import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGE_SCRIPT = ROOT / "scripts" / "package_skill.py"
INSTALL_SCRIPT = ROOT / "scripts" / "install_skill.py"
VERIFY_SCRIPT = ROOT / "scripts" / "verify_release.py"


class PackagingTests(unittest.TestCase):
    def test_package_is_reproducible_and_symlink_free(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            command = [
                sys.executable,
                str(PACKAGE_SCRIPT),
                "--root",
                str(ROOT),
                "--version",
                "1.2.0",
                "--output-dir",
                str(output),
            ]
            first = subprocess.run(command, check=False, capture_output=True, text=True)
            self.assertEqual(0, first.returncode, first.stderr)
            archive = output / "audit-installed-skill-v1.2.0.zip"
            digest_one = hashlib.sha256(archive.read_bytes()).hexdigest()
            second = subprocess.run(command, check=False, capture_output=True, text=True)
            self.assertEqual(0, second.returncode, second.stderr)
            digest_two = hashlib.sha256(archive.read_bytes()).hexdigest()
            self.assertEqual(digest_one, digest_two)
            with zipfile.ZipFile(archive) as handle:
                names = handle.namelist()
                self.assertEqual(names, sorted(names))
                self.assertIn("audit-installed-skill/SKILL.md", names)
                self.assertIn("README.md", names)
                self.assertIn("INSTALL.md", names)
                self.assertIn("install_skill.py", names)
                self.assertIn("manifest.json", names)
                manifest = json.loads(handle.read("manifest.json").decode("utf-8"))
                listed = {entry["path"] for entry in manifest["files"]}
                self.assertIn("install_skill.py", listed)
                for entry in manifest["files"]:
                    self.assertEqual(entry["size"], len(handle.read(entry["path"])))
                    self.assertEqual(entry["sha256"], hashlib.sha256(handle.read(entry["path"])).hexdigest())
                for info in handle.infolist():
                    self.assertFalse((info.external_attr >> 16) & 0o170000 == 0o120000)
                    self.assertNotIn(".env", info.filename)
                    self.assertNotIn("runs/", info.filename)

    def test_dry_run_is_non_mutating_and_apply_creates_client_paths(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory)
            output = workspace / "dist"
            built = subprocess.run(
                [
                    sys.executable,
                    str(PACKAGE_SCRIPT),
                    "--root",
                    str(ROOT),
                    "--version",
                    "1.2.0",
                    "--output-dir",
                    str(output),
                ],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(0, built.returncode, built.stderr)
            package = output / "audit-installed-skill-v1.2.0.zip"
            destination = workspace / "client"
            dry = subprocess.run(
                [sys.executable, str(INSTALL_SCRIPT), "--package", str(package), "--client", "codex", "--destination", str(destination)],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(0, dry.returncode, dry.stderr)
            self.assertFalse(destination.exists())
            applied = subprocess.run(
                [sys.executable, str(INSTALL_SCRIPT), "--package", str(package), "--client", "claude", "--destination", str(destination), "--apply"],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(0, applied.returncode, applied.stderr)
            canonical = destination / ".agents" / "skills" / "audit-installed-skill"
            link = destination / ".claude" / "skills" / "audit-installed-skill"
            self.assertTrue((canonical / "SKILL.md").is_file())
            self.assertTrue(link.is_symlink())
            self.assertEqual(canonical.resolve(), link.resolve())

    def test_installer_refuses_symlink_destination(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory)
            output = workspace / "dist"
            built = subprocess.run(
                [sys.executable, str(PACKAGE_SCRIPT), "--root", str(ROOT), "--version", "1.2.0", "--output-dir", str(output)],
                check=False, capture_output=True, text=True,
            )
            self.assertEqual(0, built.returncode, built.stderr)
            target = workspace / "real-target"
            target.mkdir()
            linked = workspace / "linked-target"
            linked.symlink_to(target)
            result = subprocess.run(
                [sys.executable, str(INSTALL_SCRIPT), "--package", str(output / "audit-installed-skill-v1.2.0.zip"), "--client", "codex", "--destination", str(linked)],
                check=False, capture_output=True, text=True,
            )
            self.assertEqual(2, result.returncode)
            self.assertIn("symlink", result.stdout)

    def test_manifest_version_and_changelog_are_aligned(self) -> None:
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertIn("## [1.2.0]", changelog)
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            result = subprocess.run(
                [sys.executable, str(PACKAGE_SCRIPT), "--root", str(ROOT), "--version", "1.2.0", "--output-dir", str(output)],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(0, result.returncode, result.stderr)
            manifest = json.loads((output / "audit-installed-skill-v1.2.0.manifest.json").read_text(encoding="utf-8"))
            self.assertEqual("1.2.0", manifest["version"])
            self.assertEqual("v1.2.0", manifest["tag"])
            self.assertTrue(manifest["files"])

    def test_release_verifier_checks_metadata_before_tag_exists(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            built = subprocess.run(
                [sys.executable, str(PACKAGE_SCRIPT), "--root", str(ROOT), "--version", "1.2.0", "--output-dir", str(output)],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(0, built.returncode, built.stderr)
            result = subprocess.run(
                [sys.executable, str(VERIFY_SCRIPT), "--root", str(ROOT), "--version", "1.2.0", "--manifest", str(output / "audit-installed-skill-v1.2.0.manifest.json")],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(0, result.returncode, result.stderr)
            payload = json.loads(result.stdout)
            self.assertEqual("1.2.0", payload["changelog_version"])
            self.assertEqual("1.2.0", payload["manifest_version"])

    def test_package_refuses_version_not_in_changelog(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                [sys.executable, str(PACKAGE_SCRIPT), "--root", str(ROOT), "--version", "9.9.9", "--output-dir", str(Path(directory) / "dist")],
                check=False, capture_output=True, text=True,
            )
            self.assertEqual(2, result.returncode)
            self.assertIn("CHANGELOG", result.stdout)


if __name__ == "__main__":
    unittest.main()
