#!/usr/bin/env python3
"""Verify immutable migration hashes against the commit declared by the manifest."""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "migration" / "manifest.json"
HASH_LIST = ROOT / "migration" / "source-sha256.txt"
COMMIT_RE = re.compile(r"^[0-9a-f]{40}$")
HASH_RE = re.compile(r"^(?P<digest>[0-9a-f]{64})\s+\*?(?P<path>.+)$")
SENSITIVE_PATH_RE = re.compile(
    r"(?i)(?:^|/)(?:\.env(?:\..*)?|credentials?|cookies?|tokens?|secrets?|"
    r"id_(?:rsa|dsa|ecdsa|ed25519)|[^/]+\.(?:pem|key|p12|pfx))(?:$|/)"
)


def parse_hash_entries(
    lines: list[str], declared_count: object
) -> tuple[list[tuple[str, str]], list[dict[str, str]], int]:
    """Parse a snapshot list without reading any listed path."""
    failures: list[dict[str, str]] = []
    entries: list[tuple[str, str]] = []
    seen_paths: set[str] = set()
    listed_count = 0
    if type(declared_count) is not int or declared_count <= 0:
        failures.append(
            {
                "path": "manifest:source_derived_inventory.file_count",
                "reason": "invalid_declared_file_count",
            }
        )
    for line_number, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        listed_count += 1
        match = HASH_RE.fullmatch(line)
        if match is None:
            failures.append({"path": f"line:{line_number}", "reason": "invalid_hash_line"})
            continue
        relative = match.group("path")
        if relative in seen_paths:
            failures.append({"path": relative, "reason": "duplicate_snapshot_path"})
            continue
        seen_paths.add(relative)
        if SENSITIVE_PATH_RE.search(relative):
            failures.append({"path": relative, "reason": "sensitive_path_not_read"})
            continue
        entries.append((match.group("digest"), relative))
    if type(declared_count) is int and listed_count != declared_count:
        failures.append(
            {
                "path": "manifest:source_derived_inventory.file_count",
                "reason": "declared_file_count_mismatch",
                "expected": str(declared_count),
                "actual": str(listed_count),
            }
        )
    return entries, failures, listed_count


def main() -> int:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    commit = str(manifest.get("source_retirement", {}).get("first_target_commit", ""))
    if not COMMIT_RE.fullmatch(commit):
        print(json.dumps({"status": "invalid_manifest", "error": "invalid first_target_commit"}))
        return 2
    declared_count = manifest.get("source_derived_inventory", {}).get("file_count")
    entries, failures, listed_count = parse_hash_entries(
        HASH_LIST.read_text(encoding="utf-8").splitlines(), declared_count
    )
    verified = 0
    for expected_digest, relative in entries:
        completed = subprocess.run(
            ["git", "show", f"{commit}:{relative}"],
            cwd=ROOT,
            check=False,
            capture_output=True,
        )
        if completed.returncode != 0:
            failures.append({"path": relative, "reason": "missing_from_snapshot"})
            continue
        actual = hashlib.sha256(completed.stdout).hexdigest()
        if actual != expected_digest:
            failures.append({"path": relative, "reason": "hash_mismatch"})
            continue
        verified += 1
    payload = {
        "status": "verified" if not failures else "failed",
        "snapshot_commit": commit,
        "declared_file_count": declared_count,
        "listed_file_count": listed_count,
        "verified_file_count": verified,
        "failure_count": len(failures),
        "failures": failures[:20],
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
