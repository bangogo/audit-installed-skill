#!/usr/bin/env python3
"""Build a deterministic, symlink-free distribution archive for the Skill."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import zipfile
from pathlib import Path
from typing import Iterable


PACKAGE_NAME = "audit-installed-skill"
DEFAULT_VERSION = "1.2.0"
SKILL_FILES = (
    "SKILL.md",
    "agents/openai.yaml",
    "references",
    "scripts",
)
SENSITIVE_PARTS = {
    ".env",
    ".git",
    ".gitignore",
    "__pycache__",
    "dist",
    "runs",
}
SENSITIVE_SUFFIXES = (".pem", ".key", ".p12", ".pfx")
VERSION_RE = re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+(?:[-+][0-9A-Za-z.-]+)?$")
CHANGELOG_VERSION_RE = re.compile(r"^## \[([^\]]+)\]", re.MULTILINE)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git_value(root: Path, *args: str) -> str:
    try:
        result = subprocess.run(
            ["git", *args], cwd=root, check=False, capture_output=True, text=True
        )
    except OSError:
        return "unknown"
    return result.stdout.strip() if result.returncode == 0 else "unknown"


def validate_version(version: str) -> str:
    if not VERSION_RE.fullmatch(version):
        raise ValueError(f"invalid semantic version: {version}")
    return version


def is_safe_relative(path: Path) -> bool:
    return not path.is_absolute() and ".." not in path.parts and not any(
        part in SENSITIVE_PARTS for part in path.parts
    ) and not path.name.endswith(SENSITIVE_SUFFIXES)


def collect_skill_files(skill_root: Path) -> list[tuple[str, Path]]:
    collected: list[tuple[str, Path]] = []
    for item in SKILL_FILES:
        source = skill_root / item
        if not source.exists():
            raise FileNotFoundError(f"required Skill path is missing: {source}")
        if source.is_symlink():
            raise ValueError(f"Skill distribution refuses symlink: {source}")
        if source.is_file():
            relative = Path(item)
            if not is_safe_relative(relative):
                raise ValueError(f"unsafe Skill path: {relative}")
            collected.append((f"{PACKAGE_NAME}/{relative.as_posix()}", source))
            continue
        for child in sorted(source.rglob("*")):
            if child.is_symlink():
                raise ValueError(f"Skill distribution refuses symlink: {child}")
            # Local bytecode caches are never packaged; their presence after a
            # test run is normal, so skip them silently rather than failing.
            if "__pycache__" in child.parts or child.suffix == ".pyc":
                continue
            if not child.is_file():
                continue
            relative = child.relative_to(skill_root)
            if not is_safe_relative(relative):
                raise ValueError(f"unsafe Skill path: {relative}")
            collected.append((f"{PACKAGE_NAME}/{relative.as_posix()}", child))
    return sorted(collected)


def readme_files(root: Path, staging_manifest: dict[str, object]) -> dict[str, bytes]:
    readme = root / "README.md"
    if not readme.is_file() or readme.is_symlink():
        raise FileNotFoundError("root README.md is required for distribution")
    version = staging_manifest["version"]
    install = f"""# 安装说明

本 ZIP 是无符号链接、可重复构建的 `audit-installed-skill` v{version} 运行包。
克隆或解压后，从外层目录（含 `install_skill.py` 与 `audit-installed-skill/`）执行下面任一路线。

## 路线 A：一行复制到用户级目录（最快）

把 Skill 目录复制到对应客户端的用户级目录，新建上下文即可用：

```bash
# Codex：新版优先 ~/.codex/skills/（OpenAI 系统技能也在此）；官方文档另有 ~/.agents/skills/
cp -R audit-installed-skill ~/.codex/skills/

# Claude Code：~/.claude/skills/ 支持符号链接，无需复制第二份
cp -R audit-installed-skill ~/.claude/skills/

# WorkBuddy：放进其 Skill 目录，或通过应用内 Marketplace 安装
```

随后 Codex 调用 `$audit-installed-skill`，Claude Code 调用 `/audit-installed-skill`，并给出唯一目标路径。

## 路线 B：可校验的安全安装器（项目级，默认 dry-run）

```bash
# 1. 先校验完整性
shasum -a 256 audit-installed-skill-v{version}.zip      # 与同目录 .sha256 比对

# 2. 先看计划，确认后再加 --apply
python3 install_skill.py --package audit-installed-skill-v{version}.zip \\
  --client codex --destination /absolute/path/to/project
python3 install_skill.py --package audit-installed-skill-v{version}.zip \\
  --client claude --destination /absolute/path/to/project --apply
```

`--client` 可选 `codex | claude | workbuddy | generic`，统一安装到项目的 `.agents/skills/`；Claude 额外建立 `.claude/skills/audit-installed-skill` → `.agents/skills/audit-installed-skill` 的相对链接。安装器拒绝相对/越界目标、路径穿越、ZIP 符号链接和未授权覆盖。

## 验证

新建上下文，给出唯一目标路径；Codex 调用 `$audit-installed-skill`，Claude Code 调用 `/audit-installed-skill`。完整说明见外层 `README.md`。
"""
    manifest = (json.dumps(staging_manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
    return {
        "README.md": readme.read_bytes(),
        "INSTALL.md": install.encode("utf-8"),
        "install_skill.py": (root / "scripts" / "install_skill.py").read_bytes(),
        "manifest.json": manifest,
    }


def zip_bytes(files: Iterable[tuple[str, bytes]]) -> bytes:
    from io import BytesIO

    buffer = BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, data in sorted(files):
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = (0o100644 & 0xFFFF) << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, data)
    return buffer.getvalue()


def build_package(root: Path, version: str, output_dir: Path) -> dict[str, object]:
    version = validate_version(version)
    changelog = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    match = CHANGELOG_VERSION_RE.search(changelog)
    if not match or match.group(1) != version:
        raise ValueError("requested version must match the first CHANGELOG version")
    skill_root = root / ".agents" / "skills" / PACKAGE_NAME
    skill_files = collect_skill_files(skill_root)
    file_entries: list[dict[str, object]] = []
    payload: list[tuple[str, bytes]] = []
    for archive_name, source in skill_files:
        data = source.read_bytes()
        payload.append((archive_name, data))
        file_entries.append({
            "path": archive_name,
            "size": len(data),
            "sha256": sha256_bytes(data),
        })
    manifest: dict[str, object] = {
        "schema_version": 1,
        "package_name": PACKAGE_NAME,
        "version": version,
        "tag": f"v{version}",
        "source_commit": git_value(root, "rev-parse", "HEAD"),
        "files": file_entries,
        "exclusions": ["symlinks", "secrets", "git metadata", "run workspaces", "migration snapshots"],
    }
    outer = readme_files(root, manifest)
    for name, data in outer.items():
        if name == "manifest.json":
            continue
        file_entries.append({
            "path": name,
            "size": len(data),
            "sha256": sha256_bytes(data),
        })
    manifest["files"] = sorted(file_entries, key=lambda item: str(item["path"]))
    outer["manifest.json"] = (json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
    payload.extend(outer.items())
    archive_data = zip_bytes(payload)
    output_dir.mkdir(parents=True, exist_ok=True)
    archive_path = output_dir / f"{PACKAGE_NAME}-v{version}.zip"
    sha_path = output_dir / f"{PACKAGE_NAME}-v{version}.sha256"
    manifest_path = output_dir / f"{PACKAGE_NAME}-v{version}.manifest.json"
    archive_path.write_bytes(archive_data)
    digest = sha256_bytes(archive_data)
    sha_path.write_text(f"{digest}  {archive_path.name}\n", encoding="utf-8")
    manifest["archive"] = archive_path.name
    manifest["archive_sha256"] = digest
    manifest["archive_size"] = len(archive_data)
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return {
        "version": version,
        "archive": str(archive_path),
        "sha256": digest,
        "manifest": str(manifest_path),
        "file_count": len(file_entries),
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default=DEFAULT_VERSION)
    parser.add_argument("--output-dir", type=Path, default=Path("dist"))
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        result = build_package(args.root.resolve(), args.version, args.output_dir.resolve())
    except (OSError, ValueError) as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False))
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
