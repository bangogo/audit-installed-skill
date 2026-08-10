#!/usr/bin/env python3
"""Verify version metadata, tag identity, and optional clean-tree release gates."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path


VERSION_HEADING = re.compile(r"^## \[([^\]]+)\]", re.MULTILINE)


def git(root: Path, *args: str) -> tuple[int, str]:
    result = subprocess.run(["git", *args], cwd=root, check=False, capture_output=True, text=True)
    return result.returncode, result.stdout.strip()


def verify(root: Path, version: str, manifest_path: Path, *, require_tag: bool, require_clean: bool) -> dict[str, object]:
    changelog = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    match = VERSION_HEADING.search(changelog)
    changelog_version = match.group(1) if match else None
    if changelog_version != version:
        raise ValueError(f"CHANGELOG first version is {changelog_version!r}, expected {version!r}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("version") != version or manifest.get("tag") != f"v{version}":
        raise ValueError("package manifest version/tag mismatch")
    tag_code, tag = git(root, "describe", "--tags", "--exact-match", "HEAD")
    tag_ok = tag_code == 0 and tag == f"v{version}"
    if require_tag and not tag_ok:
        raise ValueError(f"HEAD is not tagged exactly v{version}: {tag or 'no exact tag'}")
    status_code, status = git(root, "status", "--short")
    status_lines = [line for line in status.splitlines() if line.strip()]
    untracked = [line[3:] for line in status_lines if line.startswith("?? ")]
    tracked_dirty = [line for line in status_lines if not line.startswith("?? ")]
    clean = status_code == 0 and not tracked_dirty
    if require_clean and not clean:
        raise ValueError("tracked worktree is not clean")
    return {
        "version": version,
        "changelog_version": changelog_version,
        "manifest_version": manifest.get("version"),
        "tag": tag or None,
        "tag_matches": tag_ok,
        "worktree_clean": clean,
        "untracked_paths": untracked,
        "manifest": str(manifest_path),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--require-tag", action="store_true")
    parser.add_argument("--require-clean", action="store_true")
    args = parser.parse_args()
    try:
        result = verify(args.root.resolve(), args.version, args.manifest.resolve(), require_tag=args.require_tag, require_clean=args.require_clean)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False))
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
