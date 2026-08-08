#!/usr/bin/env python3
"""Create a bounded, read-only static inventory of a local Skill directory."""

from __future__ import annotations

import argparse
from collections import Counter
import errno
import hashlib
import json
import os
import posixpath
import re
import stat
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import urlsplit, urlunsplit

try:
    import yaml
except ImportError:  # pragma: no cover - exercised by the CLI environment gate
    yaml = None


if yaml is not None:
    class StrictSafeLoader(yaml.SafeLoader):
        """SafeLoader variant that rejects ambiguous duplicate mapping keys."""


    def _construct_unique_mapping(loader: Any, node: Any, deep: bool = False) -> dict[Any, Any]:
        mapping: dict[Any, Any] = {}
        for key_node, value_node in node.value:
            key = loader.construct_object(key_node, deep=deep)
            try:
                duplicate = key in mapping
            except TypeError as error:
                raise yaml.constructor.ConstructorError(
                    "while constructing a mapping",
                    node.start_mark,
                    "found an unhashable mapping key",
                    key_node.start_mark,
                ) from error
            if duplicate:
                raise yaml.constructor.ConstructorError(
                    "while constructing a mapping",
                    node.start_mark,
                    f"found duplicate key: {key!r}",
                    key_node.start_mark,
                )
            mapping[key] = loader.construct_object(value_node, deep=deep)
        return mapping


    StrictSafeLoader.add_constructor(
        yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
        _construct_unique_mapping,
    )
else:  # pragma: no cover - used only to keep module globals explicit without PyYAML
    StrictSafeLoader = None


class DependencyError(RuntimeError):
    """Raised when strict Skill validation cannot run safely."""


SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv", "venv", "dist", "build"}
SENSITIVE_NAMES = {
    ".env",
    ".git-credentials",
    ".netrc",
    ".npmrc",
    ".pypirc",
    "credentials.json",
    "id_dsa",
    "id_ecdsa",
    "id_ed25519",
    "id_rsa",
    "secrets.json",
}
SENSITIVE_SUFFIXES = {".jks", ".key", ".keystore", ".p12", ".pem", ".pfx"}
BINARY_SUFFIXES = {
    ".7z", ".a", ".avi", ".bin", ".bmp", ".db", ".dmg", ".doc", ".docx",
    ".dylib", ".eot", ".exe", ".flac", ".gif", ".gz", ".ico", ".jpeg", ".jpg",
    ".m4a", ".mkv", ".mov", ".mp3", ".mp4", ".o", ".ogg", ".otf", ".pdf",
    ".png", ".ppt", ".pptx", ".pyc", ".rar", ".so", ".sqlite", ".tar", ".tiff",
    ".ttf", ".wav", ".webm", ".webp", ".woff", ".woff2", ".xls", ".xlsx", ".zip",
}
SENSITIVE_STEMS = {
    "auth",
    "authentication",
    "cookie",
    "cookies",
    "password",
    "passwords",
    "personal-data",
    "personal_data",
    "personaldata",
    "session",
    "sessions",
}
SENSITIVE_NAME_RE = re.compile(
    r"(?:^\.env(?:\..+)?$|(?:^|[._-])(?:api[._-]?key|auth|authentication|cookie|cookies|credential|credentials|password|passwords|personal[._-]?data|private[._-]?key|secret|secrets|session|sessions|token)(?:[._-]|$))",
    re.IGNORECASE,
)
BASE_FRONTMATTER_FIELDS = {
    "allowed-tools", "compatibility", "description", "license", "metadata", "name"
}
PUBLIC_FRONTMATTER_FIELDS = ("name", "description", "license", "compatibility")
FRONTMATTER_RE = re.compile(r"\A---\r?\n(?P<metadata>.*?)\r?\n---(?:\r?\n|\Z)", re.DOTALL)
SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MARKDOWN_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
URL_RE = re.compile(r"https?://[^\s)\]>'\"]+")
SECRET_ASSIGNMENT_RE = re.compile(
    r"(?i)\b(api[._ -]?key|cookie|password|private[._ -]?key|secret|token)\s*[:=]\s*([^\s,;]+)"
)
BEARER_RE = re.compile(r"(?i)\bbearer\s+[a-z0-9._~+/-]+")
MODEL_PATTERNS = (
    re.compile(r"\bgpt-image-[a-z0-9.-]+\b", re.IGNORECASE),
    re.compile(r"\bgpt-[a-z0-9.-]+\b", re.IGNORECASE),
    re.compile(r"\bdall-e(?:-[a-z0-9.-]+)?\b", re.IGNORECASE),
    re.compile(r"\bclaude-[a-z0-9.-]+\b", re.IGNORECASE),
    re.compile(r"\bgemini-[a-z0-9.-]+\b", re.IGNORECASE),
    re.compile(r"\bmidjourney\b", re.IGNORECASE),
    re.compile(r"\bstable diffusion(?:\s+[a-z0-9.-]+)?\b", re.IGNORECASE),
)
TOOL_PATTERNS = (
    re.compile(r"\bimagegen\b", re.IGNORECASE),
    re.compile(r"\bplaywright(?:-cli)?\b", re.IGNORECASE),
    re.compile(r"\bbrowser-use\b", re.IGNORECASE),
    re.compile(r"\bmcp__[a-zA-Z0-9_-]+__[a-zA-Z0-9_-]+\b"),
    re.compile(r"\btools\.[a-zA-Z0-9_]+\b"),
)
RISK_PATTERNS = {
    "pipe-to-shell": re.compile(r"(?:curl|wget)[^\n|]{0,240}\|\s*(?:bash|sh)\b", re.IGNORECASE),
    "recursive-delete": re.compile(r"\brm\s+-[^\n]*r[^\n]*f\b", re.IGNORECASE),
    "privileged-command": re.compile(r"\bsudo\b", re.IGNORECASE),
    "external-write": re.compile(r"\b(?:git\s+push|deploy|publish|send[_ -]?(?:mail|message))\b", re.IGNORECASE),
    "credential-material": re.compile(r"\b(?:cookie|password|api[_ -]?key|secret|token|private[_ -]?key)\b", re.IGNORECASE),
}


def _is_sensitive_component(name: str) -> bool:
    candidate = Path(name)
    lowered = name.lower()
    stem = candidate.stem.lower()
    return (
        lowered in SENSITIVE_NAMES
        or candidate.suffix.lower() in SENSITIVE_SUFFIXES
        or stem in SENSITIVE_STEMS
        or bool(SENSITIVE_NAME_RE.search(lowered))
    )


def is_sensitive(path: Path, root: Path | None = None) -> bool:
    if root is not None:
        try:
            parts = path.relative_to(root).parts
        except ValueError:
            parts = (path.name,)
    elif path.is_absolute():
        parts = (path.name,)
    else:
        parts = path.parts
    return any(_is_sensitive_component(part) for part in parts)


def redact_scalar(value: str) -> str:
    value = URL_RE.sub(
        lambda match: sanitize_external_url(match.group(0)) or "<redacted-url>",
        value,
    )
    value = SECRET_ASSIGNMENT_RE.sub(lambda match: f"{match.group(1)}=<redacted>", value)
    return BEARER_RE.sub("Bearer <redacted>", value)


def infer_role(relative: Path, sensitive: bool = False) -> str:
    if sensitive:
        return "sensitive_skipped"
    normalized = relative.as_posix()
    if normalized == "SKILL.md":
        return "instruction_entrypoint"
    if normalized == "agents/openai.yaml":
        return "interface_metadata"
    if normalized.startswith("references/"):
        return "progressive_reference"
    if normalized.startswith("scripts/"):
        return "executable_logic"
    if normalized.startswith("assets/"):
        return "output_asset"
    if relative.name.lower().startswith("license") or relative.name.lower() in {"copying", "notice"}:
        return "license_or_notice"
    if normalized.endswith("plugin.json") or relative.name in {"package.json", "pyproject.toml"}:
        return "manifest_or_package"
    if any(part in {"test", "tests", "eval", "evals"} for part in relative.parts):
        return "test_or_evaluation"
    return "supporting_file"


def _open_flags(*, directory: bool = False) -> int:
    flags = os.O_RDONLY
    if directory and hasattr(os, "O_DIRECTORY"):
        flags |= os.O_DIRECTORY
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    return flags


def open_pinned_directory(path: Path) -> int:
    """Pin the requested root inode before traversal and reject root swaps/symlinks."""
    try:
        before = os.lstat(path)
    except OSError as error:
        raise FileNotFoundError(f"target does not exist or cannot be inspected: {path}") from error
    if stat.S_ISLNK(before.st_mode):
        raise OSError("target path must not be a symlink")
    if not stat.S_ISDIR(before.st_mode):
        raise NotADirectoryError(f"target is not a directory: {path}")
    descriptor = os.open(path, _open_flags(directory=True))
    opened = os.fstat(descriptor)
    if (opened.st_dev, opened.st_ino) != (before.st_dev, before.st_ino):
        os.close(descriptor)
        raise OSError("target directory changed while being opened")
    return descriptor


def _read_pinned_file(
    descriptor: int,
    before: os.stat_result,
    relative: Path,
    max_text_bytes: int,
) -> tuple[str | None, str, int | None, str | None]:
    opened = os.fstat(descriptor)
    if (opened.st_dev, opened.st_ino) != (before.st_dev, before.st_ino):
        return None, "race_skipped", opened.st_size, None
    if not stat.S_ISREG(opened.st_mode):
        return None, "nonregular_skipped", opened.st_size, None
    if opened.st_size > max_text_bytes:
        return None, "size_skipped", opened.st_size, None
    if relative.suffix.lower() in BINARY_SUFFIXES:
        return None, "binary_skipped", opened.st_size, None

    chunks: list[bytes] = []
    total = 0
    while True:
        chunk = os.read(descriptor, min(65536, max_text_bytes + 1 - total))
        if not chunk:
            break
        chunks.append(chunk)
        total += len(chunk)
        if total > max_text_bytes:
            return None, "size_skipped", opened.st_size, None
    data = b"".join(chunks)
    if b"\x00" in data:
        return None, "binary_skipped", opened.st_size, None
    try:
        text = data.decode("utf-8")
    except UnicodeError:
        return None, "decode_skipped", opened.st_size, None
    return text, "scanned", opened.st_size, hashlib.sha256(data).hexdigest()


def inspect_regular_file(
    path: Path,
    max_text_bytes: int,
) -> tuple[str | None, str, int | None, str | None]:
    """Read and hash one stable regular-file descriptor without following symlinks."""
    try:
        before = os.lstat(path)
    except OSError:
        return None, "read_error", None, None
    if stat.S_ISLNK(before.st_mode):
        return None, "symlink_skipped", before.st_size, None
    if not stat.S_ISREG(before.st_mode):
        return None, "nonregular_skipped", before.st_size, None

    try:
        descriptor = os.open(path, _open_flags())
    except OSError as error:
        status = "symlink_skipped" if error.errno == errno.ELOOP else "read_error"
        return None, status, before.st_size, None
    try:
        return _read_pinned_file(descriptor, before, path, max_text_bytes)
    except OSError:
        return None, "read_error", before.st_size, None
    finally:
        os.close(descriptor)


def inspect_regular_file_at(
    parent_descriptor: int,
    name: str,
    before: os.stat_result,
    relative: Path,
    max_text_bytes: int,
) -> tuple[str | None, str, int | None, str | None]:
    try:
        descriptor = os.open(name, _open_flags(), dir_fd=parent_descriptor)
    except OSError as error:
        status = "symlink_skipped" if error.errno == errno.ELOOP else "read_error"
        return None, status, before.st_size, None
    try:
        return _read_pinned_file(descriptor, before, relative, max_text_bytes)
    except OSError:
        return None, "read_error", before.st_size, None
    finally:
        os.close(descriptor)


def inventory_from_directory(
    root_descriptor: int,
    max_text_bytes: int,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[Path, str], set[str], list[str]]:
    files: list[dict[str, Any]] = []
    symlinks: list[dict[str, Any]] = []
    texts: dict[Path, str] = {}
    directories: set[str] = {"."}
    warnings: list[str] = []

    def walk(directory_descriptor: int, parent: Path) -> None:
        try:
            names = sorted(os.listdir(directory_descriptor))
        except OSError:
            warnings.append(f"Could not list {parent.as_posix() or '.'}; subtree skipped")
            return
        for name in names:
            relative = parent / name if parent.parts else Path(name)
            try:
                before = os.stat(
                    name,
                    dir_fd=directory_descriptor,
                    follow_symlinks=False,
                )
            except OSError:
                warnings.append(f"Could not inspect {relative.as_posix()}; entry skipped")
                continue
            if stat.S_ISLNK(before.st_mode):
                symlinks.append(
                    {
                        "path": relative.as_posix(),
                        "target": "<redacted>",
                        "kind": "unknown",
                        "within_root": False,
                        "target_exists": False,
                    }
                )
                continue
            if stat.S_ISDIR(before.st_mode):
                if name in SKIP_DIRS:
                    continue
                child_descriptor: int | None = None
                try:
                    child_descriptor = os.open(
                        name,
                        _open_flags(directory=True),
                        dir_fd=directory_descriptor,
                    )
                    opened = os.fstat(child_descriptor)
                except OSError:
                    if child_descriptor is not None:
                        os.close(child_descriptor)
                    warnings.append(
                        f"Could not safely open {relative.as_posix()}; subtree skipped"
                    )
                    continue
                if (opened.st_dev, opened.st_ino) != (before.st_dev, before.st_ino):
                    os.close(child_descriptor)
                    warnings.append(
                        f"Directory changed while opening {relative.as_posix()}; subtree skipped"
                    )
                    continue
                directories.add(relative.as_posix())
                try:
                    walk(child_descriptor, relative)
                finally:
                    os.close(child_descriptor)
                continue
            if not stat.S_ISREG(before.st_mode):
                continue

            sensitive = is_sensitive(relative)
            if sensitive:
                text, content_status, size_bytes, digest = (
                    None,
                    "sensitive_skipped",
                    before.st_size,
                    None,
                )
            else:
                text, content_status, size_bytes, digest = inspect_regular_file_at(
                    directory_descriptor,
                    name,
                    before,
                    relative,
                    max_text_bytes,
                )
            if text is not None:
                texts[relative] = text
            if content_status in {"read_error", "race_skipped", "symlink_skipped"}:
                warnings.append(
                    f"Could not safely snapshot {relative.as_posix()}; content and hash skipped"
                )
            files.append(
                {
                    "path": relative.as_posix(),
                    "role": infer_role(relative, sensitive=sensitive),
                    "size_bytes": size_bytes,
                    "lines": len(text.splitlines()) if text is not None else None,
                    "sha256": digest,
                    "content_status": content_status,
                }
            )

    walk(root_descriptor, Path())
    return sorted(files, key=lambda item: item["path"]), symlinks, texts, directories, warnings


def collect_matches(texts: Iterable[str], patterns: Iterable[re.Pattern[str]]) -> list[str]:
    values: set[str] = set()
    for text in texts:
        for pattern in patterns:
            values.update(match.group(0) for match in pattern.finditer(text))
    return sorted(values, key=str.casefold)


def discover_entrypoints(
    files: Iterable[dict[str, Any]],
    *,
    standard_skill: bool,
    root_name: str,
    frontmatter_name: str | None,
    texts: dict[Path, str] | None = None,
) -> tuple[list[dict[str, str]], list[dict[str, Any]]]:
    """Discover user-invocable surfaces without executing or trusting target text."""
    entrypoints: dict[str, dict[str, str]] = {}

    def add(logical_id: str, kind: str, path: str, runtime: str, invocation: str) -> None:
        if not SKILL_NAME_RE.fullmatch(logical_id):
            return
        surface_id = f"{kind}:{logical_id}"
        entrypoints.setdefault(
            surface_id,
            {
                "surface_id": surface_id,
                "logical_id": logical_id,
                "type": kind,
                "path": path,
                "runtime": runtime,
                "invocation": invocation,
            },
        )

    if standard_skill:
        logical_id = frontmatter_name or root_name
        add(logical_id, "skill", "SKILL.md", "codex", f"${logical_id}")

    for item in files:
        path = Path(item["path"])
        if path.as_posix() == "SKILL.md":
            continue
        lowered_parts = tuple(part.casefold() for part in path.parts)
        if path.name == "SKILL.md" and len(path.parts) >= 2:
            logical_id = path.parent.name
            top = lowered_parts[0]
            kind = "codex" if top in {"codex-skills", ".codex-skills"} else "skill"
            add(logical_id, kind, path.as_posix(), "codex", f"${logical_id}")
            continue
        if path.suffix.casefold() != ".md":
            continue
        parent = path.parent.name.casefold()
        logical_id = path.stem
        if parent in {"skills", "commands"} and len(path.parts) <= 3:
            add(logical_id, "canonical", path.as_posix(), "claude", f"/{logical_id}")
        elif parent in {"prompts", "codex-prompts"} and len(path.parts) <= 3:
            add(
                logical_id,
                "prompt",
                path.as_posix(),
                "codex",
                f"/prompts:{logical_id}",
            )

    ordered_entrypoints = [entrypoints[key] for key in sorted(entrypoints)]
    surfaces_by_logical: dict[str, list[dict[str, str]]] = {}
    for item in ordered_entrypoints:
        surfaces_by_logical.setdefault(item["logical_id"], []).append(item)

    source_priority = {"canonical": 0, "skill": 1, "codex": 2, "prompt": 3}
    available_texts = texts or {}
    logical_capabilities: list[dict[str, Any]] = []
    for logical_id, surfaces in sorted(surfaces_by_logical.items()):
        ordered_sources = sorted(
            surfaces,
            key=lambda item: (source_priority.get(item["type"], 9), item["path"]),
        )
        primary_source_path = ordered_sources[0]["path"]
        display_name = logical_id
        for source in ordered_sources:
            source_text = available_texts.get(Path(source["path"]), "")
            heading = re.search(r"(?m)^#(?!#)\s+(.+?)\s*$", source_text)
            if heading:
                display_name = re.sub(r"[`*_]", "", heading.group(1)).strip()
                break
        logical_capabilities.append(
            {
                "logical_id": logical_id,
                "display_name": display_name,
                "primary_source_path": primary_source_path,
                "source_paths": [item["path"] for item in ordered_sources],
                "surface_ids": sorted(item["surface_id"] for item in surfaces),
            }
        )
    return ordered_entrypoints, logical_capabilities


def sanitize_external_url(value: str) -> str | None:
    """Return an origin only; paths and credentials may contain secrets."""
    try:
        parsed = urlsplit(value)
        hostname = parsed.hostname
        port = parsed.port
    except ValueError:
        return None
    if parsed.scheme not in {"http", "https"} or not hostname:
        return None
    display_host = f"[{hostname}]" if ":" in hostname else hostname
    netloc = f"{display_host}:{port}" if port is not None else display_host
    return urlunsplit((parsed.scheme, netloc, "", "", ""))


def parse_and_validate_skill(root: Path, skill_text: str | None) -> tuple[dict[str, str], list[str], dict[str, Any]]:
    if skill_text is None:
        return {}, [], {
            "status": "invalid",
            "errors": [{"code": "unreadable-skill-md", "message": "SKILL.md could not be read as bounded UTF-8 text"}],
            "extensions": [],
        }
    if yaml is None:
        raise DependencyError("PyYAML is required for strict SKILL.md frontmatter validation")
    match = FRONTMATTER_RE.match(skill_text)
    errors: list[dict[str, str]] = []
    if not match:
        return {}, [], {
            "status": "invalid",
            "errors": [{"code": "invalid-frontmatter", "message": "SKILL.md must start with YAML frontmatter"}],
            "extensions": [],
        }
    try:
        loaded = yaml.load(match.group("metadata"), Loader=StrictSafeLoader)
    except yaml.YAMLError:
        loaded = None
        errors.append({"code": "invalid-yaml", "message": "SKILL.md frontmatter is not valid YAML"})
    if not isinstance(loaded, dict):
        if not errors:
            errors.append({"code": "invalid-frontmatter-type", "message": "SKILL.md frontmatter must be a mapping"})
        loaded = {}

    extensions = sorted(str(key) for key in loaded if key not in BASE_FRONTMATTER_FIELDS)
    name = loaded.get("name")
    description = loaded.get("description")
    if not isinstance(name, str) or not name.strip():
        errors.append({"code": "invalid-name", "message": "name must be a non-empty string"})
    else:
        name = name.strip()
        if len(name) > 64 or not SKILL_NAME_RE.fullmatch(name):
            errors.append({"code": "invalid-name-format", "message": "name must be 1-64 lowercase letters, digits, or single hyphens"})
        if name != root.name:
            errors.append({"code": "name-directory-mismatch", "message": "name must match the parent directory"})
    if not isinstance(description, str) or not description.strip():
        errors.append({"code": "invalid-description", "message": "description must be a non-empty string"})
    elif len(description.strip()) > 1024:
        errors.append({"code": "description-too-long", "message": "description must not exceed 1024 characters"})
    compatibility = loaded.get("compatibility")
    if compatibility is not None and (not isinstance(compatibility, str) or not 1 <= len(compatibility.strip()) <= 500):
        errors.append({"code": "invalid-compatibility", "message": "compatibility must be a 1-500 character string"})
    license_value = loaded.get("license")
    if license_value is not None and not isinstance(license_value, str):
        errors.append({"code": "invalid-license", "message": "license must be a string"})
    metadata = loaded.get("metadata")
    if metadata is not None and not isinstance(metadata, dict):
        errors.append({"code": "invalid-metadata", "message": "metadata must be a mapping"})
    elif isinstance(metadata, dict):
        if any(not isinstance(key, str) for key in metadata):
            errors.append(
                {
                    "code": "invalid-metadata-key",
                    "message": "metadata keys must be strings",
                }
            )
        if any(not isinstance(value, str) for value in metadata.values()):
            errors.append(
                {
                    "code": "invalid-metadata-value",
                    "message": "metadata values must be strings",
                }
            )
    allowed_tools = loaded.get("allowed-tools")
    if allowed_tools is not None and not isinstance(allowed_tools, str):
        errors.append(
            {
                "code": "invalid-allowed-tools",
                "message": "allowed-tools must be a string",
            }
        )
    if not skill_text[match.end():].strip():
        errors.append({"code": "empty-body", "message": "SKILL.md must contain Markdown instructions after frontmatter"})

    public: dict[str, str] = {}
    for key in PUBLIC_FRONTMATTER_FIELDS:
        value = loaded.get(key)
        if isinstance(value, str):
            public[key] = redact_scalar(value.strip())
    metadata_keys = sorted(str(key) for key in metadata) if isinstance(metadata, dict) else []
    return public, metadata_keys, {
        "status": "invalid" if errors else "valid",
        "errors": errors,
        "extensions": extensions,
    }


def inspect_skill(target: Path | str, max_text_bytes: int = 524288) -> dict[str, Any]:
    if max_text_bytes < 1:
        raise OSError("max_text_bytes must be a positive integer")
    target_path = Path(os.path.abspath(Path(target).expanduser()))
    if target_path.name == "SKILL.md":
        try:
            target_stat = os.lstat(target_path)
        except OSError as error:
            raise FileNotFoundError(f"target does not exist: {target_path}") from error
        if stat.S_ISLNK(target_stat.st_mode):
            raise OSError("target path must not be a symlink")
        if not stat.S_ISREG(target_stat.st_mode):
            raise NotADirectoryError(f"target is not a regular SKILL.md file: {target_path}")
        root = target_path.parent
    else:
        root = target_path

    root_descriptor = open_pinned_directory(root)
    try:
        files, symlinks, texts, directories, warnings = inventory_from_directory(
            root_descriptor,
            max_text_bytes,
        )
    finally:
        os.close(root_descriptor)

    skill_md = Path("SKILL.md")
    skill_present = any(item["path"] == "SKILL.md" for item in files)
    if not skill_present:
        frontmatter: dict[str, str] = {}
        metadata_keys: list[str] = []
        validation = {
            "status": "nonstandard",
            "errors": [{"code": "missing-skill-md", "message": "SKILL.md is missing"}],
            "extensions": [],
        }
    else:
        frontmatter, metadata_keys, validation = parse_and_validate_skill(root, texts.get(skill_md))
    standard_skill = validation["status"] == "valid"
    skill_match = FRONTMATTER_RE.match(texts.get(skill_md, ""))
    allowed_tools_declared = bool(
        skill_match
        and re.search(r"(?m)^allowed-tools\s*:", skill_match.group("metadata"))
    )

    links: list[dict[str, Any]] = []
    external_urls: set[str] = set()
    inventory_paths = {item["path"] for item in files} | directories
    for source, text in texts.items():
        relative_source = source.as_posix()
        external_urls.update(
            sanitized
            for value in URL_RE.findall(text)
            if (sanitized := sanitize_external_url(value)) is not None
        )
        if source.suffix.lower() != ".md":
            continue
        for raw_target in MARKDOWN_LINK_RE.findall(text):
            target_value = raw_target.strip().strip("<>")
            if target_value.startswith("#") or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target_value):
                continue
            path_part = target_value.split("#", 1)[0].split("?", 1)[0]
            normalized_target = posixpath.normpath(
                posixpath.join(source.parent.as_posix(), path_part)
            )
            target_within_root = not (
                posixpath.isabs(path_part)
                or normalized_target == ".."
                or normalized_target.startswith("../")
            )
            display_target = (
                "<redacted-sensitive-path>"
                if is_sensitive(Path(path_part))
                else path_part
            )
            links.append(
                {
                    "source": relative_source,
                    "target": display_target,
                    "exists": target_within_root and normalized_target in inventory_paths,
                    "within_root": target_within_root,
                }
            )

    risk_signals: list[dict[str, Any]] = []
    roles_by_path = {item["path"]: item["role"] for item in files}
    for source, text in texts.items():
        for line_number, line in enumerate(text.splitlines(), start=1):
            for kind, pattern in RISK_PATTERNS.items():
                if pattern.search(line):
                    source_path = source.as_posix()
                    risk_signals.append(
                        {
                            "kind": kind,
                            "file": source_path,
                            "source_role": roles_by_path.get(source_path, "supporting_file"),
                            "line": line_number,
                            "evidence": f"{kind} pattern matched; source text omitted",
                        }
                    )

    missing_links = [link for link in links if not link["exists"] or not link["within_root"]]
    if validation["status"] == "nonstandard":
        warnings.append("SKILL.md is missing; target is a nonstandard local bundle")
    elif validation["errors"]:
        warnings.append(f"SKILL.md failed {len(validation['errors'])} strict validation check(s)")
    if validation["extensions"]:
        warnings.append("Client extension field(s) recorded without exposing their values")
    if missing_links:
        warnings.append(f"{len(missing_links)} local Markdown link(s) are missing or escape the target root")
    if symlinks:
        warnings.append(f"{len(symlinks)} symlink(s) were recorded with redacted targets and not followed")
    skipped = [item for item in files if item["content_status"] != "scanned"]
    if skipped:
        warnings.append(f"{len(skipped)} file(s) were not loaded as text for safety or compatibility")

    all_text = list(texts.values())
    entrypoints, logical_capabilities = discover_entrypoints(
        files,
        standard_skill=standard_skill,
        root_name=root.name,
        frontmatter_name=frontmatter.get("name"),
        texts=texts,
    )
    risk_counts_by_kind = dict(
        sorted(Counter(item["kind"] for item in risk_signals).items())
    )
    risk_counts_by_role = dict(
        sorted(Counter(item["source_role"] for item in risk_signals).items())
    )
    return {
        "skill_root": str(root),
        "standard_skill": standard_skill,
        "validation": validation,
        "frontmatter": frontmatter,
        "metadata_keys": metadata_keys,
        "allowed_tools_declared": allowed_tools_declared,
        "evidence_level": "static",
        "runtime_verified": False,
        "logical_capabilities": logical_capabilities,
        "entrypoints": entrypoints,
        "files": files,
        "symlinks": symlinks,
        "links": links,
        "missing_links": missing_links,
        "external_urls": sorted(external_urls),
        "mentions": {
            "models": collect_matches(all_text, MODEL_PATTERNS),
            "tools": collect_matches(all_text, TOOL_PATTERNS),
        },
        "risk_signals": risk_signals,
        "warnings": warnings,
        "summary": {
            "file_count": len(files),
            "text_scanned_count": len(texts),
            "sensitive_skipped_count": sum(item["content_status"] == "sensitive_skipped" for item in files),
            "missing_link_count": len(missing_links),
            "risk_signal_count": len(risk_signals),
            "risk_signal_counts_by_kind": risk_counts_by_kind,
            "risk_signal_counts_by_role": risk_counts_by_role,
            "logical_capability_count": len(logical_capabilities),
            "entrypoint_count": len(entrypoints),
        },
    }


def render_markdown(report: dict[str, Any]) -> str:
    name = report.get("frontmatter", {}).get("name") or "nonstandard target"
    lines = [
        f"# Static inventory: {name}",
        "",
        f"- Root: `{report['skill_root']}`",
        f"- Standard Skill: `{str(report['standard_skill']).lower()}`",
        f"- Validation: `{report['validation']['status']}`",
        "- Evidence: static inspection only; risk signals are review locations, not proven vulnerabilities.",
        "",
        "## Files",
        "",
        "| Path | Role | Bytes | Lines | Content status |",
        "|---|---|---:|---:|---|",
    ]
    if report["entrypoints"]:
        lines[7:7] = [
            "## Entrypoints",
            "",
            "| Surface ID | Logical ID | Type | Runtime | Path |",
            "|---|---|---|---|---|",
            *[
                f"| `{item['surface_id']}` | `{item['logical_id']}` | {item['type']} | {item['runtime']} | `{item['path']}` |"
                for item in report["entrypoints"]
            ],
            "",
        ]
    for item in report["files"]:
        lines.append(
            f"| `{item['path']}` | {item['role']} | {item['size_bytes'] if item['size_bytes'] is not None else '-'} | "
            f"{item['lines'] if item['lines'] is not None else '-'} | {item['content_status']} |"
        )
    if report["warnings"]:
        lines.extend(["", "## Warnings", ""])
        lines.extend(f"- {warning}" for warning in report["warnings"])
    return "\n".join(lines) + "\n"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path)
    parser.add_argument("--format", choices=("json", "markdown"), default="json")
    parser.add_argument("--max-text-bytes", type=int, default=524288)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        report = inspect_skill(args.target, max_text_bytes=args.max_text_bytes)
    except (DependencyError, FileNotFoundError, NotADirectoryError, OSError) as error:
        if args.format == "json":
            print(json.dumps({"error": str(error)}, ensure_ascii=False, indent=2))
        else:
            print(f"ERROR: {error}")
        return 2
    if args.format == "json":
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(render_markdown(report), end="")
    return 0 if report["standard_skill"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
