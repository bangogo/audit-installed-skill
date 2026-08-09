#!/usr/bin/env python3
"""Validate the three Markdown contracts produced by audit-installed-skill."""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import stat
import sys
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class Issue:
    code: str
    section: str
    message: str
    file: str = ""


CONTRACTS: dict[str, dict[str, tuple[str, ...]]] = {
    "manual": {
        "30秒上手": ("30秒上手", "30 second quick start"),
        "能力地图": ("能力地图", "capability map"),
        "相似能力怎么选": ("相似能力怎么选", "how to choose similar capabilities"),
        "输入要求": ("输入要求", "input requirements"),
        "Skill 选择总表": ("Skill 选择总表", "skill selection index"),
        "逐 Skill 详细说明": ("逐 Skill 详细说明", "per-skill details"),
        "使用流程": ("使用流程", "usage flow"),
        "输出与验收": ("输出与验收", "outputs and acceptance"),
        "常见问题": ("常见问题", "common problems"),
        "安全与权限": ("安全与权限", "safety and permissions"),
    },
    "principles": {
        "30秒结论": ("30秒结论", "30 second verdict"),
        "系统构成": ("系统构成", "system anatomy"),
        "工作流程": ("工作流程", "working flow"),
        "决策机制": ("决策机制", "decision mechanism"),
        "内部术语说明": ("内部术语说明", "internal terminology"),
        "模型工具与依赖": ("模型工具与依赖", "models tools and dependencies"),
        "文件职责": ("文件职责", "file roles"),
        "限制与风险": ("限制与风险", "limitations and risks"),
    },
    "boundary": {
        "30秒结论": ("30秒结论", "30 second verdict"),
        "测试范围与环境": ("测试范围与环境", "test scope and environment"),
        "证据字段说明": ("证据字段说明", "evidence field glossary"),
        "能力边界": ("能力边界", "capability boundaries"),
        "用户用例": ("用户用例", "user cases"),
        "不能做": ("不能做", "cannot do"),
        "未执行与阻塞": ("未执行与阻塞", "not run and blocked"),
        "复测建议": ("复测建议", "retest guidance"),
    },
}
PACKAGE_FILES = {
    "01-使用手册.md": "manual",
    "02-工作原理.md": "principles",
    "03-边界与用例.md": "boundary",
}
H2_RE = re.compile(r"(?m)^##(?!#)\s+(.+?)\s*$")
H3_RE = re.compile(r"(?m)^###(?!#)\s+(.+?)\s*$")
H1_RE = re.compile(r"(?m)^#(?!#)\s+(.+?)\s*$")
FENCE_START_RE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
HTML_COMMENT_RE = re.compile(r"<!--.*?(?:-->|\Z)", re.DOTALL)
MERMAID_DECLARATION_RE = re.compile(
    r"^\s*(?:flowchart|graph|sequenceDiagram|stateDiagram(?:-v2)?|classDiagram|"
    r"erDiagram|journey|gantt|timeline|mindmap|pie|quadrantChart|"
    r"requirementDiagram|gitGraph|C4\w*)\b",
    re.IGNORECASE,
)
TABLE_ROW_RE = re.compile(r"^\s*\|.*\|\s*$")
TABLE_SEPARATOR_RE = re.compile(r"^\s*\|(?:\s*:?-{3,}:?\s*\|)+\s*$")
FLOW_RE = re.compile(r"MERMAID_FLOW_MARKER|[^\n]{1,80}→[^\n]{1,80}")
STATUS_CELL_RE = re.compile(
    r"^(?:`(?:not_run|static_pass|live_pass|live_conditional|blocked|failed)`|"
    r"(?:not_run|static_pass|live_pass|live_conditional|blocked|failed))$"
)
EVIDENCE_LAYERS = ("mentioned", "declared", "available", "executed")
CAPABILITY_ROUTES = ("supported", "conditional", "unsupported")
ROUTE_COLUMN_ALIASES = {"route", "路由"}
INPUT_CATEGORY_ALIASES = {
    "必需": ("必需", "required"),
    "推荐": ("推荐", "recommended"),
    "可选": ("可选", "optional"),
    "禁止": ("禁止", "forbidden", "prohibited"),
}
MODE_ALIASES = {"decomposition": "principles"}
TITLE_ALIASES = {
    "manual": ("使用手册", "user manual"),
    "principles": ("工作原理", "working principles", "how it works"),
    "boundary": ("边界与用例", "boundaries and cases", "boundary and cases"),
}
SUMMARY_MAX_DATA_ROWS = 8
CASE_COLUMN_ALIASES = {
    "request": {"请求", "自然请求", "用户请求", "prompt", "userprompt"},
    "expected": {"预期", "可观察预期", "预期结果", "expected", "observableresult", "observableexpectedresult"},
    "actual": {"实际", "实际与证据", "实际结果", "证据", "actual", "actualresult", "actualevidence", "evidence"},
    "status": {"状态", "status"},
}
LOGICAL_INDEX_SECTION_ALIASES = ("Skill 选择总表", "skill selection index")
LOGICAL_DETAIL_SECTION_ALIASES = ("逐 Skill 详细说明", "per-skill details")
SURFACE_MATRIX_SECTION_ALIASES = ("逐入口执行矩阵", "entrypoint execution matrix")
LOGICAL_INDEX_COLUMNS = {
    "logical_id": {"skill调用名", "skill", "调用名"},
    "display_name": {"中文名称", "名称", "displayname"},
    "purpose": {"作用", "它能做什么", "purpose"},
    "when_to_use": {"什么时候使用", "使用时机", "whentouse"},
    "output": {"主要产物", "输出", "output"},
    "validation": {"本次验证", "验证结论", "validation"},
}
SIMILAR_CAPABILITY_COLUMNS = {
    "shared_goal": {"共同目标", "sharedgoal"},
    "logical_id": {"skill", "skill调用名", "调用名"},
    "concrete_work": {"它具体做什么", "具体工作", "concretework"},
    "execution": {"执行方式", "execution"},
    "output": {"主要产物", "output"},
    "cost": {"使用条件代价", "使用条件与代价", "条件代价", "cost"},
    "choose_when": {"什么时候选", "选择规则", "choosewhen"},
}
DETAIL_FIELD_ALIASES = {
    "business_problem": {"它解决什么问题", "业务问题"},
    "trigger_scenarios": {"什么时候使用", "典型场景"},
    "anti_scenarios": {"不适用场景", "不要用于"},
    "inputs": {"需要准备", "输入"},
    "steps": {"会经历什么", "执行过程"},
    "outputs": {"会得到什么", "交付物"},
    "acceptance": {"如何验收", "验收标准"},
    "dependencies": {"依赖与影响", "资源与副作用"},
    "adjacent": {"相邻skill怎么选", "相邻能力怎么选"},
    "invocations": {"调用示例", "怎么调用"},
    "validation": {"本次验证", "验证结论"},
    "sources": {"来源", "证据来源"},
}
SURFACE_MATRIX_COLUMNS = {
    "surface_id": {"surfaceid"},
    "logical_id": {"logicalid"},
    "kind": {"类型", "type"},
    "route": {"route", "路由"},
    "status": {"status", "状态"},
    "test_depth": {"testdepth", "测试深度"},
    "evidence_level": {"evidencelevel", "证据等级"},
    "run_id": {"runid"},
    "actual": {"实际与证据", "actualevidence"},
    "artifact": {"产物", "artifact"},
}
TEST_DEPTHS = {"static", "smoke", "e2e"}
EVIDENCE_LEVELS = {
    "static", "structural", "local_runtime", "live_external", "production", "real_user"
}
EVIDENCE_LEVEL_ORDER = (
    "static", "structural", "local_runtime", "live_external", "production", "real_user"
)
EXECUTION_STATUSES = {
    "not_run", "static_pass", "live_pass", "live_conditional", "blocked", "failed"
}
EVIDENCE_CONTRACTS = {"legacy", "accepted"}
ACCEPTANCE_TRUE_FIELDS = (
    "invocation_observed",
    "semantic_result_accepted",
    "artifact_result_accepted",
)
MACHINE_TERMS = (
    "logical_id", "surface_id", "run_id", "test_depth", "evidence_level",
    "live_pass", "live_conditional", "static_pass", "not_run", "live_external",
    "local_runtime", "real_user", "production", "canonical:", "codex:", "prompt:",
)
HUMAN_STATUS_LABELS = {
    "not_run": "尚未执行",
    "static_pass": "从说明和代码看具备，但未实际运行",
    "live_pass": "按预期完成",
    "live_conditional": "完成主要步骤，但有部分条件未满足",
    "blocked": "因环境、权限、额度或超时未能完成",
    "failed": "执行后结果不符合要求",
}


def normalize_heading(value: str) -> str:
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", value.casefold())


def strip_fenced_blocks(text: str) -> str:
    """Ignore report-like Markdown inside code fences while preserving Mermaid presence."""
    output: list[str] = []
    fence_character = ""
    fence_length = 0
    mermaid_fence = False
    mermaid_declaration_seen = False
    for line in text.splitlines():
        if not fence_character:
            match = FENCE_START_RE.match(line)
            if not match:
                output.append(line)
                continue
            fence_character = match.group(1)[0]
            fence_length = len(match.group(1))
            mermaid_fence = match.group(2).strip().casefold() == "mermaid"
            mermaid_declaration_seen = False
            continue
        if re.match(
            rf"^\s*{re.escape(fence_character)}{{{fence_length},}}\s*$",
            line,
        ):
            if mermaid_fence and mermaid_declaration_seen:
                output.append("MERMAID_FLOW_MARKER")
            fence_character = ""
            fence_length = 0
            mermaid_fence = False
            mermaid_declaration_seen = False
        elif mermaid_fence and MERMAID_DECLARATION_RE.search(line):
            mermaid_declaration_seen = True
    return "\n".join(output)


def route_column_values(text: str) -> tuple[bool, set[str]]:
    matching_table = False
    values: set[str] = set()
    for headers, rows in extract_tables(text):
        normalized_headers = [normalize_cell(header) for header in headers]
        indexes = [
            index
            for index, header in enumerate(normalized_headers)
            if header in ROUTE_COLUMN_ALIASES
        ]
        if indexes:
            matching_table = matching_table or bool(rows)
        for row in rows:
            for index in indexes:
                for route in CAPABILITY_ROUTES:
                    if re.search(rf"\b{route}\b", row[index], re.IGNORECASE):
                        values.add(route)
    return matching_table, values


def extract_sections(text: str) -> dict[str, list[str]]:
    matches = list(H2_RE.finditer(text))
    sections: dict[str, list[str]] = {}
    for index, match in enumerate(matches):
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        sections.setdefault(normalize_heading(match.group(1)), []).append(text[start:end].strip())
    return sections


def extract_h3_sections(text: str) -> list[tuple[str, str]]:
    matches = list(H3_RE.finditer(text))
    sections: list[tuple[str, str]] = []
    for index, match in enumerate(matches):
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        sections.append((match.group(1).strip(), text[start:end].strip()))
    return sections


def matching_bodies(sections: dict[str, list[str]], aliases: Iterable[str]) -> list[str]:
    keys = {normalize_heading(alias) for alias in aliases}
    return [body for key, bodies in sections.items() if key in keys for body in bodies]


def contract_body(sections: dict[str, list[str]], mode: str, canonical: str) -> str:
    return "\n".join(matching_bodies(sections, CONTRACTS[mode][canonical]))


def table_data_row_count(text: str) -> int:
    """Count Markdown table body rows without treating prose pipes as tables."""
    return sum(len(rows) for _, rows in extract_tables(text))


def split_table_row(line: str) -> list[str]:
    content = line.strip()
    if content.startswith("|"):
        content = content[1:]
    if content.endswith("|"):
        content = content[:-1]

    cells: list[str] = []
    current: list[str] = []
    index = 0
    while index < len(content):
        character = content[index]
        if character == "\\" and index + 1 < len(content) and content[index + 1] == "|":
            current.append("|")
            index += 2
            continue
        if character == "|":
            cells.append("".join(current).strip())
            current = []
        else:
            current.append(character)
        index += 1
    cells.append("".join(current).strip())
    return cells


def extract_tables(text: str) -> list[tuple[list[str], list[list[str]]]]:
    """Return Markdown table headers and data rows from a section."""
    lines = text.splitlines()
    tables: list[tuple[list[str], list[list[str]]]] = []
    index = 0
    while index + 1 < len(lines):
        if TABLE_ROW_RE.match(lines[index]) and TABLE_SEPARATOR_RE.match(lines[index + 1]):
            headers = split_table_row(lines[index])
            rows: list[list[str]] = []
            index += 2
            while index < len(lines) and TABLE_ROW_RE.match(lines[index]):
                row = split_table_row(lines[index])
                if len(row) == len(headers):
                    rows.append(row)
                index += 1
            tables.append((headers, rows))
            continue
        index += 1
    return tables


def normalize_cell(value: str) -> str:
    return normalize_heading(value.replace("`", ""))


def table_has_columns(headers: list[str], required: Iterable[str]) -> bool:
    normalized = {normalize_cell(header) for header in headers}
    return set(required).issubset(normalized)


def find_case_table(text: str) -> tuple[list[str], list[list[str]]] | None:
    for headers, rows in extract_tables(text):
        normalized = [normalize_cell(header) for header in headers]
        if all(any(header in aliases for header in normalized) for aliases in CASE_COLUMN_ALIASES.values()):
            return headers, rows
    return None


def find_semantic_table(
    text: str,
    columns: dict[str, set[str]],
) -> tuple[list[str], list[list[str]], dict[str, int]] | None:
    for headers, rows in extract_tables(text):
        normalized = [normalize_cell(header) for header in headers]
        indexes: dict[str, int] = {}
        for field, aliases in columns.items():
            try:
                indexes[field] = next(
                    index for index, header in enumerate(normalized) if header in aliases
                )
            except StopIteration:
                break
        if len(indexes) == len(columns):
            return headers, rows, indexes
    return None


def machine_value(value: str) -> str:
    """Read a machine value from either a raw cell or a human label with a code."""
    backticked = re.findall(r"`([^`]+)`", value)
    if backticked:
        return backticked[-1].strip()
    return value.strip().strip("`").strip()


def inspect_target(target: Path) -> dict[str, object]:
    inspector_path = Path(__file__).with_name("inspect_skill.py")
    spec = importlib.util.spec_from_file_location("audit_skill_target_inspector", inspector_path)
    if spec is None or spec.loader is None:
        raise OSError(f"Could not load inspector: {inspector_path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module.inspect_skill(target)


def load_evidence(path: Path) -> tuple[list[dict[str, object]], list[Issue]]:
    records: list[dict[str, object]] = []
    issues: list[Issue] = []
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as error:
        return [], [Issue("read-error", "evidence", str(error), str(path))]
    for line_number, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        try:
            value = json.loads(line)
        except json.JSONDecodeError as error:
            issues.append(
                Issue(
                    "invalid-evidence-json",
                    "evidence",
                    f"Line {line_number}: {error.msg}",
                    str(path),
                )
            )
            continue
        if not isinstance(value, dict):
            issues.append(
                Issue(
                    "invalid-evidence-record",
                    "evidence",
                    f"Line {line_number} must be a JSON object",
                    str(path),
                )
            )
            continue
        records.append(value)
    return records, issues


def validate_live_acceptance(
    record: dict[str, object],
    *,
    surface_id: str,
    evidence_path: Path,
) -> list[Issue]:
    issues: list[Issue] = []
    if record.get("transcript_blocker"):
        issues.append(Issue(
            "unaccepted-live-pass", "evidence",
            f"{surface_id} live_pass retains a blocked transcript",
            str(evidence_path),
        ))
    acceptance = record.get("acceptance")
    if not isinstance(acceptance, dict):
        return [Issue(
            "unaccepted-live-pass", "evidence",
            f"{surface_id} live_pass has no acceptance object", str(evidence_path),
        )]
    if not str(acceptance.get("method", "")).strip():
        issues.append(Issue(
            "unaccepted-live-pass", "evidence",
            f"{surface_id} live_pass acceptance has no method", str(evidence_path),
        ))
    missing_true = [field for field in ACCEPTANCE_TRUE_FIELDS if acceptance.get(field) is not True]
    if missing_true:
        issues.append(Issue(
            "unaccepted-live-pass", "evidence",
            f"{surface_id} live_pass acceptance does not affirm: {', '.join(missing_true)}",
            str(evidence_path),
        ))
    accepted_paths = acceptance.get("accepted_artifact_paths")
    artifact_paths = record.get("artifact_paths")
    if (
        not isinstance(accepted_paths, list)
        or not accepted_paths
        or not all(str(item).strip() for item in accepted_paths)
    ):
        issues.append(Issue(
            "unaccepted-live-pass", "evidence",
            f"{surface_id} live_pass has no accepted_artifact_paths", str(evidence_path),
        ))
    elif not isinstance(artifact_paths, list) or not set(map(str, accepted_paths)).issubset(set(map(str, artifact_paths))):
        issues.append(Issue(
            "unaccepted-live-pass", "evidence",
            f"{surface_id} live_pass acceptance cites an unlisted artifact", str(evidence_path),
        ))
    else:
        evidence_root = evidence_path.parent.resolve()
        for value in accepted_paths:
            path = Path(str(value))
            candidate = path if path.is_absolute() else evidence_root / path
            try:
                metadata = candidate.lstat()
            except OSError:
                issues.append(Issue(
                    "unaccepted-live-pass", "evidence",
                    f"{surface_id} accepted artifact is missing", str(evidence_path),
                ))
                continue
            if stat.S_ISLNK(metadata.st_mode):
                issues.append(Issue(
                    "unaccepted-live-pass", "evidence",
                    f"{surface_id} accepted artifact is a symlink", str(evidence_path),
                ))
                continue
            try:
                resolved = candidate.resolve(strict=True)
                resolved.relative_to(evidence_root)
            except (OSError, ValueError):
                issues.append(Issue(
                    "unaccepted-live-pass", "evidence",
                    f"{surface_id} accepted artifact is outside the evidence root or unreadable",
                    str(evidence_path),
                ))
                continue
            if not stat.S_ISREG(metadata.st_mode):
                issues.append(Issue(
                    "unaccepted-live-pass", "evidence",
                    f"{surface_id} accepted artifact is not a regular file", str(evidence_path),
                ))
    if str(record.get("process_status", "")) != "completed":
        issues.append(Issue(
            "unaccepted-live-pass", "evidence",
            f"{surface_id} live_pass is not backed by a completed process", str(evidence_path),
        ))
    return issues


def evidence_attempt(record: dict[str, object]) -> int:
    value = record.get("attempt", 0)
    if isinstance(value, (bool, float)):
        return 0
    try:
        attempt = int(value)
    except (TypeError, ValueError):
        return 0
    return attempt if attempt > 0 else 0


CAPABILITY_CONTRACT_FIELDS = {
    "logical_id", "display_name", "primary_source_path", "job_to_be_done",
    "business_problem", "trigger_scenarios", "anti_scenarios", "required_inputs",
    "recommended_inputs", "forbidden_inputs", "user_visible_steps", "outputs",
    "prerequisites", "side_effects", "operating_cost", "adjacent_choices",
    "invocations", "source_refs",
}


def load_capability_contracts(
    path: Path,
    *,
    target: Path,
    require_adjacent: bool,
) -> tuple[dict[str, dict[str, object]], list[Issue]]:
    records, issues = load_evidence(path)
    contracts: dict[str, dict[str, object]] = {}
    target_root = (target if target.is_dir() else target.parent).resolve()
    list_fields = {
        "trigger_scenarios", "anti_scenarios", "required_inputs", "recommended_inputs",
        "forbidden_inputs", "user_visible_steps", "outputs", "prerequisites", "side_effects",
        "adjacent_choices", "invocations", "source_refs",
    }
    for number, record in enumerate(records, start=1):
        missing = sorted(CAPABILITY_CONTRACT_FIELDS - set(record))
        logical_id = str(record.get("logical_id", "")).strip()
        if missing:
            issues.append(Issue(
                "invalid-capability-contract", "contracts",
                f"Record {number} is missing: {', '.join(missing)}", str(path),
            ))
            continue
        if not logical_id:
            issues.append(Issue("invalid-capability-contract", "contracts", f"Record {number} has no logical_id", str(path)))
            continue
        if logical_id in contracts:
            issues.append(Issue("duplicate-capability-contract", "contracts", f"Duplicate logical_id: {logical_id}", str(path)))
            continue
        for field in list_fields:
            value = record.get(field)
            if not isinstance(value, list) or (field != "adjacent_choices" and not value):
                issues.append(Issue(
                    "invalid-capability-contract", "contracts",
                    f"{logical_id} requires a non-empty list for {field}", str(path),
                ))
        for field in (
            "display_name", "primary_source_path", "job_to_be_done", "business_problem", "operating_cost"
        ):
            if not isinstance(record.get(field), str) or not str(record[field]).strip():
                issues.append(Issue(
                    "invalid-capability-contract", "contracts",
                    f"{logical_id} requires non-empty {field}", str(path),
                ))
        steps = record.get("user_visible_steps")
        if isinstance(steps, list) and not 3 <= len(steps) <= 6:
            issues.append(Issue(
                "invalid-capability-contract", "contracts",
                f"{logical_id} user_visible_steps must contain 3-6 steps", str(path),
            ))
        outputs = record.get("outputs")
        if isinstance(outputs, list) and any(
            not isinstance(item, dict) or not str(item.get("name", "")).strip()
            or not str(item.get("acceptance", "")).strip()
            for item in outputs
        ):
            issues.append(Issue(
                "invalid-capability-contract", "contracts",
                f"{logical_id} outputs require name and acceptance", str(path),
            ))
        adjacent = record.get("adjacent_choices")
        if require_adjacent and isinstance(adjacent, list) and not adjacent:
            issues.append(Issue(
                "invalid-capability-contract", "contracts",
                f"{logical_id} requires at least one adjacent choice", str(path),
            ))
        if isinstance(adjacent, list) and any(
            not isinstance(item, dict) or not str(item.get("logical_id", "")).strip()
            or not str(item.get("choose_when", "")).strip()
            or not str(item.get("avoid_when", "")).strip()
            for item in adjacent
        ):
            issues.append(Issue(
                "invalid-capability-contract", "contracts",
                f"{logical_id} adjacent choices require logical_id, choose_when, and avoid_when", str(path),
            ))
        source_refs = record.get("source_refs")
        if isinstance(source_refs, list):
            for source_ref in source_refs:
                if not isinstance(source_ref, dict):
                    issues.append(Issue("invalid-source-ref", "contracts", f"{logical_id} has a non-object source ref", str(path)))
                    continue
                relative = str(source_ref.get("path", "")).strip()
                line_start = source_ref.get("line_start")
                line_end = source_ref.get("line_end")
                try:
                    candidate = target_root / relative
                    resolved = candidate.resolve(strict=False)
                    resolved.relative_to(target_root)
                    safe_path = not candidate.is_symlink() and candidate.is_file()
                except (OSError, ValueError):
                    safe_path = False
                if not relative or not safe_path or not isinstance(line_start, int) or not isinstance(line_end, int) or line_start < 1 or line_end < line_start:
                    issues.append(Issue(
                        "invalid-source-ref", "contracts",
                        f"{logical_id} has invalid source reference: {relative or '<empty>'}", str(path),
                    ))
                else:
                    try:
                        source_line_count = len(candidate.read_text(encoding="utf-8").splitlines())
                    except (OSError, UnicodeError):
                        source_line_count = 0
                    if line_end > source_line_count:
                        issues.append(Issue(
                            "invalid-source-ref", "contracts",
                            f"{logical_id} source reference exceeds file length: {relative}:{line_end}", str(path),
                        ))
        primary_source = str(record.get("primary_source_path", ""))
        if isinstance(source_refs, list) and primary_source not in {
            str(item.get("path", "")) for item in source_refs if isinstance(item, dict)
        }:
            issues.append(Issue(
                "invalid-source-ref", "contracts",
                f"{logical_id} source_refs must include primary_source_path", str(path),
            ))
        contracts[logical_id] = record
    return contracts, issues


def human_status_summary(records: Iterable[dict[str, object]]) -> str:
    items = list(records)
    counts = Counter(str(record.get("status")) for record in items)
    parts = [
        f"{counts[status]}个{label}"
        for status, label in HUMAN_STATUS_LABELS.items()
        if counts.get(status)
    ]
    return f"共{len(items)}个入口：" + "，".join(parts)


def extract_logical_detail_cards(text: str) -> tuple[dict[str, dict[str, str]], list[Issue]]:
    cards: dict[str, dict[str, str]] = {}
    issues: list[Issue] = []
    for heading, body in extract_h3_sections(text):
        identifier_match = re.search(r"`([a-z0-9]+(?:-[a-z0-9]+)*)`", heading)
        if not identifier_match:
            issues.append(Issue("invalid-detail-heading", "逐 Skill 详细说明", f"Heading must include a Skill call name: {heading}"))
            continue
        logical_id = identifier_match.group(1)
        if logical_id in cards:
            issues.append(Issue("duplicate-detail-card", "逐 Skill 详细说明", f"Duplicate detail card: {logical_id}"))
            continue
        tables = extract_tables(body)
        if not tables or len(tables[0][0]) != 2:
            issues.append(Issue("invalid-detail-card", "逐 Skill 详细说明", f"{logical_id} needs a two-column detail table"))
            continue
        values: dict[str, str] = {}
        for row in tables[0][1]:
            label = normalize_cell(row[0])
            for field, aliases in DETAIL_FIELD_ALIASES.items():
                if label in {normalize_cell(alias) for alias in aliases}:
                    values[field] = row[1].strip()
                    break
        missing = sorted(set(DETAIL_FIELD_ALIASES) - set(values))
        if missing:
            issues.append(Issue(
                "incomplete-detail-card", "逐 Skill 详细说明",
                f"{logical_id} is missing detail fields: {', '.join(missing)}",
            ))
        elif any(not value for value in values.values()):
            issues.append(Issue("empty-detail-card-field", "逐 Skill 详细说明", f"{logical_id} has an empty detail field"))
        cards[logical_id] = values
    return cards, issues


def _table_rows_by_id(
    table: tuple[list[str], list[list[str]], dict[str, int]],
    id_field: str,
    *,
    section: str,
    filename: str,
) -> tuple[dict[str, dict[str, str]], list[Issue]]:
    _, rows, indexes = table
    values: dict[str, dict[str, str]] = {}
    issues: list[Issue] = []
    for row_number, row in enumerate(rows, start=1):
        identifier = machine_value(row[indexes[id_field]])
        if not identifier:
            issues.append(
                Issue("empty-coverage-id", section, f"Row {row_number} has an empty {id_field}", filename)
            )
            continue
        if identifier in values:
            issues.append(
                Issue("duplicate-coverage-id", section, f"Duplicate {id_field}: {identifier}", filename)
            )
            continue
        mapped = {field: row[index].strip() for field, index in indexes.items()}
        for field, value in mapped.items():
            if not value:
                issues.append(
                    Issue(
                        "empty-coverage-cell",
                        section,
                        f"{identifier} has an empty {field} cell",
                        filename,
                    )
                )
        values[identifier] = mapped
    return values, issues


def validate_full_coverage(
    package_root: Path,
    target: Path,
    evidence_path: Path,
    contracts_path: Path,
    evidence_contract: str = "legacy",
) -> tuple[list[Issue], dict[str, object]]:
    issues: list[Issue] = []
    summary: dict[str, object] = {
        "report_contract_version": 2,
        "business_presentation_valid": False,
        "capability_contract_complete": False,
        "inventory_complete": False,
        "execution_coverage_complete": False,
        "runtime_verified": False,
        "acceptance_verified": False,
        "evidence_contract": evidence_contract,
        "logical_count": 0,
        "entrypoint_count": 0,
        "evidence_record_count": 0,
        "e2e_pass_count": 0,
        "live_conditional_count": 0,
        "blocked_count": 0,
        "failed_count": 0,
        "status_counts": {},
        "test_depth_counts": {},
        "evidence_level_counts": {},
        "highest_evidence_level": "structural",
    }
    try:
        target_report = inspect_target(target)
    except (OSError, RuntimeError) as error:
        return [Issue("target-inspection-error", "coverage", str(error), str(target))], summary
    expected_logical = {
        str(item["logical_id"]) for item in target_report.get("logical_capabilities", [])
    }
    logical_inventory = {
        str(item["logical_id"]): item
        for item in target_report.get("logical_capabilities", [])
    }
    expected_surfaces = {
        str(item["surface_id"]) for item in target_report.get("entrypoints", [])
    }
    entrypoint_inventory = {
        str(item["surface_id"]): item
        for item in target_report.get("entrypoints", [])
    }
    summary["logical_count"] = len(expected_logical)
    summary["entrypoint_count"] = len(expected_surfaces)

    contracts, contract_issues = load_capability_contracts(
        contracts_path,
        target=target,
        require_adjacent=len(expected_logical) > 1,
    )
    issues.extend(contract_issues)
    contract_ids = set(contracts)
    for missing in sorted(expected_logical - contract_ids):
        issues.append(Issue(
            "missing-capability-contract", "contracts",
            f"Missing capability contract: {missing}", str(contracts_path),
        ))
    for extra in sorted(contract_ids - expected_logical):
        issues.append(Issue(
            "unexpected-capability-contract", "contracts",
            f"Unexpected capability contract: {extra}", str(contracts_path),
        ))
    for logical_id, contract in contracts.items():
        known_sources = set(logical_inventory.get(logical_id, {}).get("source_paths", []))
        primary_source = str(contract.get("primary_source_path", ""))
        if known_sources and primary_source not in known_sources:
            issues.append(Issue(
                "contract-source-mismatch", "contracts",
                f"{logical_id} primary_source_path is not in the inspected source inventory: {primary_source}",
                str(contracts_path),
            ))
        for adjacent in contract.get("adjacent_choices", []):
            adjacent_id = str(adjacent.get("logical_id", "")) if isinstance(adjacent, dict) else ""
            if adjacent_id not in expected_logical or adjacent_id == logical_id:
                issues.append(Issue(
                    "invalid-adjacent-capability", "contracts",
                    f"{logical_id} references an invalid adjacent Skill: {adjacent_id or '<empty>'}",
                    str(contracts_path),
                ))
    summary["capability_contract_complete"] = (
        contract_ids == expected_logical
        and not any(issue.section == "contracts" for issue in issues)
    )

    manual_path = package_root / "01-使用手册.md"
    boundary_path = package_root / "03-边界与用例.md"
    try:
        manual_sections = extract_sections(manual_path.read_text(encoding="utf-8"))
        boundary_sections = extract_sections(boundary_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError) as error:
        return [Issue("read-error", "coverage", str(error), str(package_root))], summary

    index_body = "\n".join(matching_bodies(manual_sections, LOGICAL_INDEX_SECTION_ALIASES))
    index_table = find_semantic_table(index_body, LOGICAL_INDEX_COLUMNS)
    logical_rows: dict[str, dict[str, str]] = {}
    if index_table is None or not index_table[1]:
        issues.append(
            Issue(
                "missing-logical-index",
                "Skill 选择总表",
                "Full coverage requires a non-empty business-facing Skill selection index",
                manual_path.name,
            )
        )
    else:
        logical_rows, row_issues = _table_rows_by_id(
            index_table, "logical_id", section="Skill 选择总表", filename=manual_path.name
        )
        issues.extend(row_issues)

    detail_body = "\n".join(matching_bodies(manual_sections, LOGICAL_DETAIL_SECTION_ALIASES))
    detail_cards, detail_issues = extract_logical_detail_cards(detail_body)
    issues.extend(Issue(item.code, item.section, item.message, manual_path.name) for item in detail_issues)

    surface_body = "\n".join(matching_bodies(boundary_sections, SURFACE_MATRIX_SECTION_ALIASES))
    surface_table = find_semantic_table(surface_body, SURFACE_MATRIX_COLUMNS)
    surface_rows: dict[str, dict[str, str]] = {}
    if surface_table is None or not surface_table[1]:
        issues.append(
            Issue(
                "missing-surface-matrix",
                "逐入口执行矩阵",
                "Full coverage requires a non-empty entrypoint execution matrix with all contract columns",
                boundary_path.name,
            )
        )
    else:
        surface_rows, row_issues = _table_rows_by_id(
            surface_table, "surface_id", section="逐入口执行矩阵", filename=boundary_path.name
        )
        issues.extend(row_issues)

    actual_logical = set(logical_rows)
    actual_details = set(detail_cards)
    actual_surfaces = set(surface_rows)
    for missing in sorted(expected_logical - actual_logical):
        issues.append(Issue("missing-logical-index-row", "coverage", f"Missing Skill selection row: {missing}", manual_path.name))
    for extra in sorted(actual_logical - expected_logical):
        issues.append(Issue("unexpected-logical-index-row", "coverage", f"Unexpected Skill selection row: {extra}", manual_path.name))
    for missing in sorted(expected_logical - actual_details):
        issues.append(Issue("missing-detail-card", "coverage", f"Missing detailed Skill explanation: {missing}", manual_path.name))
    for extra in sorted(actual_details - expected_logical):
        issues.append(Issue("unexpected-detail-card", "coverage", f"Unexpected detailed Skill explanation: {extra}", manual_path.name))
    for missing in sorted(expected_surfaces - actual_surfaces):
        issues.append(Issue("missing-surface-row", "coverage", f"Missing surface_id: {missing}", boundary_path.name))
    for extra in sorted(actual_surfaces - expected_surfaces):
        issues.append(Issue("unexpected-surface-row", "coverage", f"Unexpected surface_id: {extra}", boundary_path.name))

    records, evidence_issues = load_evidence(evidence_path)
    issues.extend(evidence_issues)
    summary["evidence_record_count"] = len(records)
    records_by_surface: dict[str, list[dict[str, object]]] = {}
    evidence_identities: set[tuple[object, object, object, object]] = set()
    required_evidence_fields = {
        "run_id", "surface_id", "logical_id", "attempt", "runtime", "source_path",
        "status", "test_depth",
        "evidence_level", "actual_result", "artifact_paths",
    }
    if evidence_contract == "accepted":
        required_evidence_fields.update({"case_id", "route", "process_status"})
    for record_number, record in enumerate(records, start=1):
        missing_fields = sorted(required_evidence_fields - set(record))
        if missing_fields:
            issues.append(
                Issue(
                    "invalid-evidence-record",
                    "evidence",
                    f"Record {record_number} is missing: {', '.join(missing_fields)}",
                    str(evidence_path),
                )
            )
            continue
        surface_id = str(record["surface_id"])
        records_by_surface.setdefault(surface_id, []).append(record)
        if evidence_contract == "accepted":
            expected_entrypoint = entrypoint_inventory.get(surface_id)
            if expected_entrypoint is None:
                issues.append(Issue(
                    "unexpected-evidence-surface", "evidence",
                    f"Evidence contains an unknown surface_id: {surface_id}", str(evidence_path),
                ))
            else:
                expected_logical_id = str(expected_entrypoint.get("logical_id", ""))
                if str(record.get("logical_id", "")) != expected_logical_id:
                    issues.append(Issue(
                        "evidence-logical-mismatch", "evidence",
                        f"{surface_id} logical_id does not match the inspected inventory",
                        str(evidence_path),
                    ))
                expected_source = str(expected_entrypoint.get("path", ""))
                if str(record.get("source_path", "")) != expected_source:
                    issues.append(Issue(
                        "evidence-source-mismatch", "evidence",
                        f"{surface_id} source_path does not match the inspected inventory",
                        str(evidence_path),
                    ))
        status = str(record["status"])
        if status not in EXECUTION_STATUSES or status == "not_run":
            issues.append(Issue("invalid-full-status", "evidence", f"{surface_id} has status {status}", str(evidence_path)))
        if str(record["test_depth"]) not in TEST_DEPTHS:
            issues.append(Issue("invalid-test-depth", "evidence", f"{surface_id} has invalid test_depth", str(evidence_path)))
        if str(record["evidence_level"]) not in EVIDENCE_LEVELS:
            issues.append(Issue("invalid-evidence-level", "evidence", f"{surface_id} has invalid evidence_level", str(evidence_path)))
        if not str(record["actual_result"]).strip():
            issues.append(Issue("empty-evidence-result", "evidence", f"{surface_id} has no actual_result", str(evidence_path)))
        if evidence_contract == "accepted":
            attempt = evidence_attempt(record)
            if attempt < 1:
                issues.append(Issue(
                    "invalid-evidence-attempt", "evidence",
                    f"{surface_id} has invalid attempt", str(evidence_path),
                ))
            if type(record.get("attempt")) is not int:
                issues.append(Issue(
                    "invalid-evidence-attempt", "evidence",
                    f"{surface_id} accepted evidence attempt must be a JSON integer", str(evidence_path),
                ))
            identity = (
                record.get("run_id"), record.get("case_id"),
                record.get("surface_id"), record.get("attempt"),
            )
            if identity in evidence_identities:
                issues.append(Issue(
                    "duplicate-evidence-identity", "evidence",
                    f"Duplicate accepted evidence identity: {identity}", str(evidence_path),
                ))
            evidence_identities.add(identity)
        if evidence_contract == "accepted" and status == "live_pass":
            issues.extend(validate_live_acceptance(record, surface_id=surface_id, evidence_path=evidence_path))

    for surface_id in sorted(expected_surfaces):
        if surface_id not in records_by_surface:
            issues.append(
                Issue("missing-evidence-record", "evidence", f"No evidence record for {surface_id}", str(evidence_path))
            )

    latest_by_surface: dict[str, dict[str, object]] = {}
    for surface in sorted(expected_surfaces):
        candidates = records_by_surface.get(surface, [])
        if not candidates:
            continue
        if evidence_contract == "accepted":
            latest_by_surface[surface] = max(
                enumerate(candidates),
                key=lambda item: (evidence_attempt(item[1]), item[0]),
            )[1]
        else:
            latest_by_surface[surface] = candidates[-1]
    latest_records = [latest_by_surface[surface] for surface in sorted(latest_by_surface)]
    records_by_logical: dict[str, list[dict[str, object]]] = {}
    for record in latest_records:
        records_by_logical.setdefault(str(record.get("logical_id", "")), []).append(record)
    for logical_id, row in logical_rows.items():
        contract = contracts.get(logical_id)
        if contract is None:
            continue
        if machine_value(row["logical_id"]) != logical_id:
            issues.append(Issue("logical-index-mismatch", "Skill 选择总表", f"Invalid Skill call name: {logical_id}", manual_path.name))
        if row["display_name"].strip() != str(contract.get("display_name", "")).strip():
            issues.append(Issue("logical-index-mismatch", "Skill 选择总表", f"{logical_id} display name differs from its capability contract", manual_path.name))
        if row["purpose"].strip() != str(contract.get("job_to_be_done", "")).strip():
            issues.append(Issue("logical-index-mismatch", "Skill 选择总表", f"{logical_id} purpose differs from its capability contract", manual_path.name))
        if not any(str(value) in row["when_to_use"] for value in contract.get("trigger_scenarios", [])):
            issues.append(Issue("logical-index-mismatch", "Skill 选择总表", f"{logical_id} usage timing is not grounded in its capability contract", manual_path.name))
        output_names = [
            str(item.get("name", "")) for item in contract.get("outputs", [])
            if isinstance(item, dict)
        ]
        if any(value not in row["output"] for value in output_names):
            issues.append(Issue("logical-index-mismatch", "Skill 选择总表", f"{logical_id} output summary differs from its capability contract", manual_path.name))
        expected_validation = human_status_summary(records_by_logical.get(logical_id, []))
        if row["validation"].strip() != expected_validation:
            issues.append(Issue(
                "human-status-mismatch", "Skill 选择总表",
                f"{logical_id} validation summary does not match the evidence: expected '{expected_validation}'",
                manual_path.name,
            ))
        detail = detail_cards.get(logical_id, {})
        sources_text = detail.get("sources", "")
        if str(contract.get("primary_source_path", "")) not in sources_text:
            issues.append(Issue(
                "detail-source-mismatch", "逐 Skill 详细说明",
                f"{logical_id} does not cite its primary source path", manual_path.name,
            ))
        required_detail_values: dict[str, list[str]] = {
            "business_problem": [str(contract.get("business_problem", ""))],
            "trigger_scenarios": [str(value) for value in contract.get("trigger_scenarios", [])],
            "anti_scenarios": [str(value) for value in contract.get("anti_scenarios", [])],
            "inputs": [
                str(value)
                for field in ("required_inputs", "recommended_inputs", "forbidden_inputs")
                for value in contract.get(field, [])
            ],
            "steps": [str(value) for value in contract.get("user_visible_steps", [])],
            "outputs": output_names,
            "acceptance": [
                str(item.get("acceptance", "")) for item in contract.get("outputs", [])
                if isinstance(item, dict)
            ],
            "dependencies": [
                *[str(value) for value in contract.get("prerequisites", [])],
                *[str(value) for value in contract.get("side_effects", [])],
                str(contract.get("operating_cost", "")),
            ],
            "adjacent": [
                str(value)
                for item in contract.get("adjacent_choices", [])
                if isinstance(item, dict)
                for value in (item.get("logical_id", ""), item.get("choose_when", ""), item.get("avoid_when", ""))
            ],
            "invocations": [str(value) for value in contract.get("invocations", [])],
            "validation": [expected_validation],
            "sources": [
                str(item.get("path", "")) for item in contract.get("source_refs", [])
                if isinstance(item, dict)
            ],
        }
        for field, expected_values in required_detail_values.items():
            missing_values = [value for value in expected_values if value and value not in detail.get(field, "")]
            if missing_values:
                issues.append(Issue(
                    "detail-contract-mismatch", "逐 Skill 详细说明",
                    f"{logical_id} {field} omits capability-contract content: {missing_values[0]}",
                    manual_path.name,
                ))

    for surface_id, row in surface_rows.items():
        status = machine_value(row["status"])
        depth = machine_value(row["test_depth"])
        level = machine_value(row["evidence_level"])
        route = machine_value(row["route"])
        run_id = machine_value(row["run_id"])
        if status not in EXECUTION_STATUSES or status == "not_run":
            issues.append(Issue("invalid-full-status", "逐入口执行矩阵", f"{surface_id} has status {status}", boundary_path.name))
        if depth not in TEST_DEPTHS:
            issues.append(Issue("invalid-test-depth", "逐入口执行矩阵", f"{surface_id} has test_depth {depth}", boundary_path.name))
        if level not in EVIDENCE_LEVELS:
            issues.append(Issue("invalid-evidence-level", "逐入口执行矩阵", f"{surface_id} has evidence_level {level}", boundary_path.name))
        if route not in CAPABILITY_ROUTES:
            issues.append(Issue("invalid-surface-route", "逐入口执行矩阵", f"{surface_id} has route {route}", boundary_path.name))
        matching = [
            record for record in ([latest_by_surface[surface_id]] if surface_id in latest_by_surface else [])
            if str(record.get("run_id")) == run_id
            and str(record.get("status")) == status
            and str(record.get("test_depth")) == depth
            and str(record.get("evidence_level")) == level
            and (evidence_contract == "legacy" or str(record.get("route")) == route)
        ]
        if not matching:
            issues.append(
                Issue(
                    "evidence-mismatch",
                    "逐入口执行矩阵",
                    f"{surface_id} has no evidence record matching run_id/status/depth/level",
                    boundary_path.name,
                )
            )
        if status == "live_pass" and matching and not any(record.get("artifact_paths") for record in matching):
            issues.append(Issue("missing-live-artifact", "evidence", f"{surface_id} live_pass has no artifact", str(evidence_path)))

    summary["inventory_complete"] = (
        actual_logical == expected_logical
        and actual_details == expected_logical
        and contract_ids == expected_logical
        and actual_surfaces == expected_surfaces
    )
    summary["execution_coverage_complete"] = (
        expected_surfaces == set(records_by_surface)
        and not any(issue.code in {
            "invalid-full-status", "missing-evidence-record", "unexpected-evidence-surface",
            "evidence-logical-mismatch", "evidence-source-mismatch", "invalid-evidence-attempt",
            "invalid-test-depth", "invalid-evidence-level", "empty-evidence-result",
            "invalid-evidence-record", "evidence-mismatch", "missing-live-artifact",
            "duplicate-evidence-identity",
        } for issue in issues)
    )
    status_counts = Counter(str(record.get("status")) for record in latest_records)
    depth_counts = Counter(str(record.get("test_depth")) for record in latest_records)
    level_counts = Counter(str(record.get("evidence_level")) for record in latest_records)
    summary["status_counts"] = dict(status_counts)
    summary["test_depth_counts"] = dict(depth_counts)
    summary["evidence_level_counts"] = dict(level_counts)
    observed_levels = [level for level in EVIDENCE_LEVEL_ORDER if level in level_counts]
    summary["highest_evidence_level"] = observed_levels[-1] if observed_levels else "structural"
    summary["runtime_verified"] = bool(summary["execution_coverage_complete"] and latest_records)
    acceptance_issue_codes = {
        "unaccepted-live-pass", "duplicate-evidence-identity", "invalid-evidence-attempt",
    }
    summary["acceptance_verified"] = bool(
        evidence_contract == "accepted"
        and summary["runtime_verified"]
        and status_counts.get("live_pass", 0) > 0
        and not any(issue.code in acceptance_issue_codes for issue in issues)
    )
    summary["e2e_pass_count"] = sum(
        record.get("status") == "live_pass" and record.get("test_depth") == "e2e"
        for record in latest_records
    )
    summary["live_conditional_count"] = status_counts.get("live_conditional", 0)
    summary["blocked_count"] = sum(record.get("status") == "blocked" for record in latest_records)
    summary["failed_count"] = sum(record.get("status") == "failed" for record in latest_records)
    business_issue_codes = {
        "missing-logical-index", "missing-logical-index-row", "unexpected-logical-index-row",
        "missing-detail-card", "unexpected-detail-card", "logical-index-mismatch",
        "human-status-mismatch", "detail-source-mismatch", "invalid-detail-heading",
        "invalid-detail-card", "incomplete-detail-card", "empty-detail-card-field",
        "detail-contract-mismatch",
    }
    summary["business_presentation_valid"] = (
        actual_logical == expected_logical
        and actual_details == expected_logical
        and not any(issue.code in business_issue_codes for issue in issues)
    )
    return issues, summary


def validate_text(text: str, mode: str, filename: str = "") -> list[Issue]:
    mode = MODE_ALIASES.get(mode, mode)
    if mode not in CONTRACTS:
        raise ValueError(f"unsupported mode: {mode}")
    text = strip_fenced_blocks(HTML_COMMENT_RE.sub("", text))
    issues: list[Issue] = []
    title_aliases = {normalize_heading(alias) for alias in TITLE_ALIASES[mode]}
    titles = [normalize_heading(title) for title in H1_RE.findall(text)]
    if not any(any(title.endswith(alias) for alias in title_aliases) for title in titles):
        issues.append(
            Issue(
                "missing-title",
                "title",
                f"Report must include an H1 title for {mode}",
                filename,
            )
        )
    sections = extract_sections(text)
    for canonical, aliases in CONTRACTS[mode].items():
        bodies = matching_bodies(sections, aliases)
        if not bodies:
            issues.append(Issue("missing-section", canonical, f"Missing required section: {canonical}", filename))
        elif not any(body.strip() for body in bodies):
            issues.append(Issue("empty-section", canonical, f"Required section is empty: {canonical}", filename))
    summary_section = "30秒上手" if mode == "manual" else "30秒结论"
    summary_body = contract_body(sections, mode, summary_section)
    summary_tables = extract_tables(summary_body)
    if not summary_tables:
        issues.append(
            Issue(
                "missing-table",
                summary_section,
                "The 30-second section must include a Markdown comparison table",
                filename,
            )
        )
    summary_rows = table_data_row_count(summary_body)
    if summary_tables and summary_rows == 0:
        issues.append(
            Issue(
                "empty-table",
                summary_section,
                "The 30-second comparison table must include at least one data row",
                filename,
            )
        )
    if len(summary_tables) > 1:
        issues.append(
            Issue(
                "multiple-summary-tables",
                summary_section,
                "The 30-second section must contain exactly one Markdown comparison table",
                filename,
            )
        )
    if summary_rows > SUMMARY_MAX_DATA_ROWS:
        issues.append(
            Issue(
                "summary-too-long",
                summary_section,
                f"30-second table has {summary_rows} data rows; maximum is {SUMMARY_MAX_DATA_ROWS}",
                filename,
            )
        )
    if mode == "manual":
        lower_summary = summary_body.casefold()
        leaked_terms = [term for term in MACHINE_TERMS if term.casefold() in lower_summary]
        if leaked_terms:
            issues.append(
                Issue(
                    "internal-term-in-summary",
                    "30秒上手",
                    "The business-facing summary contains internal machine terms: "
                    + ", ".join(sorted(set(leaked_terms))),
                    filename,
                )
            )
        for section in ("能力地图", "相似能力怎么选"):
            section_body = contract_body(sections, mode, section)
            tables = extract_tables(section_body)
            if section_body and not tables:
                issues.append(
                    Issue(
                        "missing-table",
                        section,
                        f"{section} must include a Markdown comparison table",
                        filename,
                    )
                )
            elif tables and not any(rows for _, rows in tables):
                issues.append(
                    Issue(
                        "empty-table",
                        section,
                        f"{section} must include at least one comparison row",
                        filename,
                    )
                )
            elif section == "能力地图" and tables and not any(
                len(headers) >= 3 and rows for headers, rows in tables
            ):
                issues.append(
                    Issue(
                        "insufficient-table-columns",
                        section,
                        "能力地图 must include a non-empty comparison table with at least three columns",
                        filename,
                    )
                )
        similar_body = contract_body(sections, mode, "相似能力怎么选")
        similar_table = find_semantic_table(similar_body, SIMILAR_CAPABILITY_COLUMNS)
        shallow = similar_table is None or not similar_table[1]
        if similar_table is not None:
            _, rows, indexes = similar_table
            for row in rows:
                for field in ("concrete_work", "execution", "output", "cost", "choose_when"):
                    value = re.sub(r"[`*_]", "", row[indexes[field]]).strip()
                    if len(value) < 4:
                        shallow = True
        if shallow:
            issues.append(
                Issue(
                    "shallow-capability-comparison",
                    "相似能力怎么选",
                    "Each option needs concrete work, execution, output, cost/conditions, and a usable choice rule",
                    filename,
                )
            )
        index_body = contract_body(sections, mode, "Skill 选择总表")
        index_table = find_semantic_table(index_body, LOGICAL_INDEX_COLUMNS)
        if index_table is None or not index_table[1]:
            issues.append(Issue(
                "invalid-logical-index", "Skill 选择总表",
                "The Skill selection index needs all business-facing columns and at least one row", filename,
            ))
        detail_body = contract_body(sections, mode, "逐 Skill 详细说明")
        detail_cards, detail_issues = extract_logical_detail_cards(detail_body)
        issues.extend(Issue(item.code, item.section, item.message, filename) for item in detail_issues)
        if not detail_cards:
            issues.append(Issue(
                "missing-detail-cards", "逐 Skill 详细说明",
                "At least one complete per-Skill detail card is required", filename,
            ))
        input_body = normalize_heading(contract_body(sections, mode, "输入要求"))
        for category, aliases in INPUT_CATEGORY_ALIASES.items():
            if input_body and not any(normalize_heading(alias) in input_body for alias in aliases):
                issues.append(
                    Issue(
                        "missing-input-category",
                        "输入要求",
                        f"Missing input category: {category}",
                        filename,
                    )
                )
    if mode == "principles" and not FLOW_RE.search(
        contract_body(sections, mode, "工作流程")
    ):
        issues.append(
            Issue(
                "missing-flow",
                "工作流程",
                "Working-principles report must include Mermaid or a compact arrow flow",
                filename,
            )
        )
    if mode == "principles":
        glossary = normalize_heading(contract_body(sections, mode, "内部术语说明"))
        for term in ("logicalid", "surfaceid", "route", "status", "testdepth", "evidencelevel"):
            if term not in glossary:
                issues.append(Issue(
                    "missing-internal-term-definition", "内部术语说明",
                    f"Missing explanation for {term}", filename,
                ))
        evidence_body = contract_body(sections, mode, "模型工具与依赖")
        if not any(
            table_has_columns(headers, EVIDENCE_LAYERS) and bool(rows)
            for headers, rows in extract_tables(evidence_body)
        ):
            issues.append(
                Issue(
                    "invalid-evidence-table",
                    "模型工具与依赖",
                    "The dependency table must use mentioned, declared, available, and executed as columns",
                    filename,
                )
            )
    if mode == "boundary":
        glossary = normalize_heading(contract_body(sections, mode, "证据字段说明"))
        for term in (
            "route", "status", "testdepth", "evidencelevel", "runid",
            "supported", "conditional", "unsupported", "livepass", "liveconditional",
            "blocked", "failed",
        ):
            if term not in glossary:
                issues.append(Issue(
                    "missing-evidence-term-definition", "证据字段说明",
                    f"Missing explanation for {term}", filename,
                ))
        route_body = contract_body(sections, mode, "能力边界")
        route_table, route_values = route_column_values(route_body)
        if not route_table:
            issues.append(
                Issue(
                    "invalid-route-table",
                    "能力边界",
                    "Capability boundaries need a route column with non-empty table rows",
                    filename,
                )
            )
        for route in CAPABILITY_ROUTES:
            if route not in route_values:
                issues.append(
                    Issue(
                        "missing-route",
                        "能力边界",
                        f"Missing capability route: {route}",
                        filename,
                    )
                )
    if mode == "boundary":
        case_body = contract_body(sections, mode, "用户用例")
        case_table = find_case_table(case_body)
        if case_table is None or not case_table[1]:
            issues.append(
                Issue(
                    "invalid-case-table",
                    "用户用例",
                    "User cases need request, expected, actual/evidence, and status columns with at least one row",
                    filename,
                )
            )
        else:
            headers, rows = case_table
            normalized_headers = [normalize_cell(header) for header in headers]
            semantic_indexes = {
                field: next(
                    index
                    for index, header in enumerate(normalized_headers)
                    if header in CASE_COLUMN_ALIASES[field]
                )
                for field in ("request", "expected", "actual")
            }
            status_index = next(
                index
                for index, header in enumerate(normalized_headers)
                if header in CASE_COLUMN_ALIASES["status"]
            )
            valid_status_seen = False
            for row_number, row in enumerate(rows, start=1):
                for field, index in semantic_indexes.items():
                    if not row[index].strip():
                        issues.append(
                            Issue(
                                "empty-case-cell",
                                "用户用例",
                                f"User case row {row_number} has an empty {field} cell",
                                filename,
                            )
                        )
                status_value = row[status_index].strip()
                if not STATUS_CELL_RE.fullmatch(status_value):
                    issues.append(
                        Issue(
                            "invalid-case-status",
                            "用户用例",
                            f"User case row {row_number} must contain exactly one execution status",
                            filename,
                        )
                    )
                else:
                    valid_status_seen = True
            if not valid_status_seen:
                issues.append(
                    Issue(
                        "missing-status",
                        "用户用例",
                        "Boundary report must use at least one explicit execution status",
                        filename,
                    )
                )
    return issues


def evaluate_package(
    directory: Path | str,
    *,
    target: Path | str | None = None,
    coverage: str = "structural",
    evidence: Path | str | None = None,
    contracts: Path | str | None = None,
    evidence_contract: str = "legacy",
) -> tuple[list[Issue], dict[str, object]]:
    root = Path(directory)
    issues: list[Issue] = []
    coverage_summary: dict[str, object] = {
        "report_contract_version": 2,
        "business_presentation_valid": False,
        "capability_contract_complete": False,
        "inventory_complete": False,
        "execution_coverage_complete": False,
        "runtime_verified": False,
        "acceptance_verified": False,
        "evidence_contract": evidence_contract,
        "logical_count": 0,
        "entrypoint_count": 0,
        "evidence_record_count": 0,
        "e2e_pass_count": 0,
        "live_conditional_count": 0,
        "blocked_count": 0,
        "failed_count": 0,
        "status_counts": {},
        "test_depth_counts": {},
        "evidence_level_counts": {},
        "highest_evidence_level": "structural",
    }
    if not root.is_dir():
        return [Issue("read-error", "package", f"Not a directory: {root}", str(root))], coverage_summary
    for filename, mode in PACKAGE_FILES.items():
        path = root / filename
        if not path.is_file():
            issues.append(Issue("missing-file", "package", f"Missing required file: {filename}", filename))
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            issues.append(Issue("read-error", "file", str(error), filename))
            continue
        file_issues = validate_text(text, mode, filename)
        if mode == "manual" and any(
            issue.code == "missing-section"
            and issue.section in {"Skill 选择总表", "逐 Skill 详细说明"}
            for issue in file_issues
        ):
            file_issues.append(Issue(
                "v1-report-contract", "package",
                "This looks like a V1 manual. Migrate it to the V2 business-facing selection index and per-Skill detail cards.",
                filename,
            ))
        issues.extend(file_issues)
    if coverage == "full":
        if target is None:
            issues.append(Issue("missing-target", "coverage", "Full coverage requires --target", str(root)))
        if evidence is None:
            issues.append(Issue("missing-evidence", "coverage", "Full coverage requires --evidence", str(root)))
        if contracts is None:
            issues.append(Issue("missing-contracts", "coverage", "Full coverage requires --contracts", str(root)))
        if (
            target is not None
            and evidence is not None
            and contracts is not None
            and all((root / name).is_file() for name in PACKAGE_FILES)
        ):
            full_issues, coverage_summary = validate_full_coverage(
                root,
                Path(target),
                Path(evidence),
                Path(contracts),
                evidence_contract,
            )
            issues.extend(full_issues)
    presentation_codes = {
        issue.code for issue in issues
        if issue.file == "01-使用手册.md"
        or issue.section in {"30秒上手", "能力地图", "相似能力怎么选", "Skill 选择总表", "逐 Skill 详细说明"}
    }
    if presentation_codes:
        coverage_summary["business_presentation_valid"] = False
    return issues, coverage_summary


def validate_package(
    directory: Path | str,
    *,
    target: Path | str | None = None,
    coverage: str = "structural",
    evidence: Path | str | None = None,
    contracts: Path | str | None = None,
    evidence_contract: str = "legacy",
) -> list[Issue]:
    return evaluate_package(
        directory,
        target=target,
        coverage=coverage,
        evidence=evidence,
        contracts=contracts,
        evidence_contract=evidence_contract,
    )[0]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "mode",
        choices=("manual", "principles", "decomposition", "boundary", "package"),
    )
    parser.add_argument("path", type=Path)
    parser.add_argument("--json", action="store_true", dest="as_json")
    parser.add_argument("--target", type=Path)
    parser.add_argument("--coverage", choices=("structural", "full"), default="structural")
    parser.add_argument("--evidence", type=Path)
    parser.add_argument("--contracts", type=Path)
    parser.add_argument("--evidence-contract", choices=sorted(EVIDENCE_CONTRACTS), default="legacy")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    coverage_summary: dict[str, object] = {}
    if args.mode == "package":
        issues, coverage_summary = evaluate_package(
            args.path,
            target=args.target,
            coverage=args.coverage,
            evidence=args.evidence,
            contracts=args.contracts,
            evidence_contract=args.evidence_contract,
        )
    else:
        try:
            text = args.path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            issues = [Issue("read-error", "file", str(error), str(args.path))]
        else:
            issues = validate_text(text, args.mode, str(args.path))
    runtime_verified = bool(
        args.mode == "package"
        and args.coverage == "full"
        and coverage_summary.get("runtime_verified")
    )
    reported_evidence_level = (
        str(coverage_summary.get("highest_evidence_level", "structural"))
        if runtime_verified
        else "structural"
    )
    acceptance_verified = bool(coverage_summary.get("acceptance_verified"))
    if acceptance_verified:
        scope_disclaimer = (
            "A valid accepted result proves inventory, execution records, and explicit acceptance assertions "
            "are aligned; it does not independently prove the reviewer's judgment, production behavior, "
            "or real-user outcomes."
        )
    elif runtime_verified:
        scope_disclaimer = (
            "A valid full result proves inventory and execution-record alignment; it does not prove "
            "source truth, semantic quality, product success, production behavior, or real-user outcomes."
        )
    else:
        scope_disclaimer = (
            "A valid result proves report structure only; it does not prove facts, MECE quality, "
            "runtime behavior, product success, or real-user outcomes."
        )
    payload = {
        "valid": not issues,
        "mode": args.mode,
        "path": str(args.path),
        "evidence_level": reported_evidence_level,
        "runtime_verified": runtime_verified,
        "acceptance_verified": acceptance_verified,
        "evidence_contract": args.evidence_contract,
        "coverage": args.coverage,
        "coverage_summary": coverage_summary,
        "scope_disclaimer": scope_disclaimer,
        "issues": [asdict(issue) for issue in issues],
    }
    if args.as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    elif issues:
        print(f"INVALID: {args.path} ({len(issues)} issue(s))")
        for issue in issues:
            print(f"- [{issue.code}] {issue.file or issue.section}: {issue.message}")
    else:
        print(f"VALID: {args.path} ({args.mode})")
    if not args.as_json:
        if runtime_verified:
            print(
                "Evidence: full inventory and execution-record alignment only; this does not prove "
                "source truth, semantic quality, production behavior, or real-user outcomes."
            )
        else:
            print(
                "Evidence: structure only; this does not prove facts, MECE quality, "
                "runtime behavior, product success, or real-user outcomes."
            )
    if any(issue.code == "read-error" for issue in issues):
        return 2
    return 0 if not issues else 1


if __name__ == "__main__":
    raise SystemExit(main())
