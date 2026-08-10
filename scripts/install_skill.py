#!/usr/bin/env python3
"""Safely install a packaged Agent Skill into a client project."""

from __future__ import annotations

import argparse
import json
import shutil
import stat
import tempfile
import zipfile
from pathlib import Path, PurePosixPath


PACKAGE_NAME = "audit-installed-skill"
CLIENTS = {"codex", "claude", "workbuddy", "generic"}


def safe_zip_member(name: str) -> bool:
    path = PurePosixPath(name)
    return bool(name) and not path.is_absolute() and ".." not in path.parts and "\\" not in name


def validate_archive(package: Path) -> tuple[dict[str, object], list[str]]:
    if package.is_symlink() or not package.is_file():
        raise ValueError("package must be a regular file, not a symlink")
    with zipfile.ZipFile(package) as archive:
        names = archive.namelist()
        for info in archive.infolist():
            if not safe_zip_member(info.filename):
                raise ValueError(f"unsafe ZIP path: {info.filename}")
            mode = (info.external_attr >> 16) & 0o170000
            if mode == stat.S_IFLNK:
                raise ValueError(f"ZIP symlinks are not allowed: {info.filename}")
        required = {"README.md", "INSTALL.md", "manifest.json", f"{PACKAGE_NAME}/SKILL.md", f"{PACKAGE_NAME}/agents/openai.yaml"}
        missing = sorted(required - set(names))
        if missing:
            raise ValueError(f"package is missing required member(s): {', '.join(missing)}")
        manifest = json.loads(archive.read("manifest.json").decode("utf-8"))
        if manifest.get("package_name") != PACKAGE_NAME:
            raise ValueError("manifest package_name mismatch")
        return manifest, names


def install_paths(destination: Path, client: str) -> tuple[Path, Path | None]:
    if client not in CLIENTS:
        raise ValueError(f"client must be one of: {', '.join(sorted(CLIENTS))}")
    canonical = destination / ".agents" / "skills" / PACKAGE_NAME
    link = destination / ".claude" / "skills" / PACKAGE_NAME if client == "claude" else None
    return canonical, link


def reject_relative_symlinks(base: Path, relative: Path = Path(".")) -> None:
    """Reject symlinks at or below the user-selected destination, not OS aliases such as /var."""
    if base.is_symlink():
        raise ValueError(f"refusing symlink in install destination: {base}")
    current = base
    for part in relative.parts:
        if part in {"", "."}:
            continue
        current = current / part
        if current.is_symlink():
            raise ValueError(f"refusing symlink in install destination: {current}")


def install_package(package: Path, destination: Path, client: str, *, apply: bool) -> dict[str, object]:
    if package.is_symlink():
        raise ValueError("package must be a regular file, not a symlink")
    if destination.is_symlink():
        raise ValueError("destination must not be a symlink")
    reject_relative_symlinks(destination)
    destination = destination.resolve()
    if not destination.is_absolute():
        raise ValueError("destination must be absolute")
    manifest, names = validate_archive(package)
    canonical, link = install_paths(destination, client)
    reject_relative_symlinks(destination, Path(".agents") / "skills")
    if link is not None:
        reject_relative_symlinks(destination, Path(".claude") / "skills")
    targets = [canonical, link] if link else [canonical]
    for target in targets:
        assert target is not None
        if target.exists() or target.is_symlink():
            raise ValueError(f"refusing to overwrite existing path: {target}")
    plan = {
        "mode": "apply" if apply else "dry-run",
        "client": client,
        "destination": str(destination),
        "canonical": str(canonical),
        "claude_link": str(link) if link else None,
        "version": manifest.get("version"),
        "member_count": len(names),
    }
    if not apply:
        return plan
    with tempfile.TemporaryDirectory(prefix="audit-skill-install-") as temp_dir:
        staging = Path(temp_dir)
        with zipfile.ZipFile(package.resolve()) as archive:
            for info in archive.infolist():
                if info.filename in {"README.md", "INSTALL.md", "manifest.json"}:
                    continue
                relative = PurePosixPath(info.filename)
                if not relative.parts or relative.parts[0] != PACKAGE_NAME:
                    continue
                target = staging.joinpath(*relative.parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(archive.read(info.filename))
        staged_skill = staging / PACKAGE_NAME
        canonical.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(staged_skill, canonical, symlinks=False)
    if link is not None:
        link.parent.mkdir(parents=True, exist_ok=True)
        link.symlink_to(Path("..") / ".." / ".agents" / "skills" / PACKAGE_NAME)
    return plan


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", type=Path, required=True)
    parser.add_argument("--client", choices=sorted(CLIENTS), required=True)
    parser.add_argument("--destination", type=Path, required=True)
    parser.add_argument("--apply", action="store_true", help="write files; default is a dry-run")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        result = install_package(args.package, args.destination, args.client, apply=args.apply)
    except (OSError, ValueError, json.JSONDecodeError, zipfile.BadZipFile) as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False))
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
