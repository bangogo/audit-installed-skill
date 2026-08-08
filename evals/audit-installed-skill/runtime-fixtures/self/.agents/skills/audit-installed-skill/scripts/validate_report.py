#!/usr/bin/env python3
"""Validate the three Markdown contracts produced by audit-installed-skill."""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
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
        "模型工具与依赖": ("模型工具与依赖", "models tools and dependencies"),
        "文件职责": ("文件职责", "file roles"),
        "限制与风险": ("限制与风险", "limitations and risks"),
    },
    "boundary": {
        "30秒结论": ("30秒结论", "30 second verdict"),
        "测试范围与环境": ("测试范围与环境", "test scope and environment"),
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
LOGICAL_CARD_SECTION_ALIASES = ("逐 Skill 使用卡", "per-skill usage cards")
SURFACE_MATRIX_SECTION_ALIASES = ("逐入口执行矩阵", "entrypoint execution matrix")
LOGICAL_CARD_COLUMNS = {
    "logical_id": {"logicalid"},
    "scenario": {"应用场景", "scenario"},
    "anti_scenario": {"不适用场景", "antiscenario"},
    "required_input": {"必需输入", "requiredinput"},
    "optional_input": {"推荐可选输入", "recommendedoptionalinput"},
    "forbidden_input": {"禁止输入", "forbiddeninput"},
    "output": {"输出", "output"},
    "prerequisite_side_effect": {"前置副作用", "prerequisitesideeffects"},
    "invocation": {"最短调用", "shortestinvocation"},
    "surfaces": {"调用入口", "entrypoints"},
    "status": {"status", "状态"},
    "test_depth": {"testdepth", "测试深度"},
    "evidence_level": {"evidencelevel", "证据等级"},
    "evidence": {"证据", "evidence"},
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
) -> tuple[list[Issue], dict[str, object]]:
    issues: list[Issue] = []
    summary: dict[str, object] = {
        "inventory_complete": False,
        "execution_coverage_complete": False,
        "runtime_verified": False,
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
    expected_surfaces = {
        str(item["surface_id"]) for item in target_report.get("entrypoints", [])
    }
    summary["logical_count"] = len(expected_logical)
    summary["entrypoint_count"] = len(expected_surfaces)

    manual_path = package_root / "01-使用手册.md"
    boundary_path = package_root / "03-边界与用例.md"
    try:
        manual_sections = extract_sections(manual_path.read_text(encoding="utf-8"))
        boundary_sections = extract_sections(boundary_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError) as error:
        return [Issue("read-error", "coverage", str(error), str(package_root))], summary

    logical_body = "\n".join(matching_bodies(manual_sections, LOGICAL_CARD_SECTION_ALIASES))
    logical_table = find_semantic_table(logical_body, LOGICAL_CARD_COLUMNS)
    logical_rows: dict[str, dict[str, str]] = {}
    if logical_table is None or not logical_table[1]:
        issues.append(
            Issue(
                "missing-logical-card-table",
                "逐 Skill 使用卡",
                "Full coverage requires a non-empty per-Skill usage-card table with all contract columns",
                manual_path.name,
            )
        )
    else:
        logical_rows, row_issues = _table_rows_by_id(
            logical_table, "logical_id", section="逐 Skill 使用卡", filename=manual_path.name
        )
        issues.extend(row_issues)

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
    actual_surfaces = set(surface_rows)
    for missing in sorted(expected_logical - actual_logical):
        issues.append(Issue("missing-logical-card", "coverage", f"Missing logical_id: {missing}", manual_path.name))
    for extra in sorted(actual_logical - expected_logical):
        issues.append(Issue("unexpected-logical-card", "coverage", f"Unexpected logical_id: {extra}", manual_path.name))
    for missing in sorted(expected_surfaces - actual_surfaces):
        issues.append(Issue("missing-surface-row", "coverage", f"Missing surface_id: {missing}", boundary_path.name))
    for extra in sorted(actual_surfaces - expected_surfaces):
        issues.append(Issue("unexpected-surface-row", "coverage", f"Unexpected surface_id: {extra}", boundary_path.name))

    records, evidence_issues = load_evidence(evidence_path)
    issues.extend(evidence_issues)
    summary["evidence_record_count"] = len(records)
    records_by_surface: dict[str, list[dict[str, object]]] = {}
    required_evidence_fields = {
        "run_id", "surface_id", "logical_id", "attempt", "runtime", "source_path",
        "status", "test_depth",
        "evidence_level", "actual_result", "artifact_paths",
    }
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
        status = str(record["status"])
        if status not in EXECUTION_STATUSES or status == "not_run":
            issues.append(Issue("invalid-full-status", "evidence", f"{surface_id} has status {status}", str(evidence_path)))
        if str(record["test_depth"]) not in TEST_DEPTHS:
            issues.append(Issue("invalid-test-depth", "evidence", f"{surface_id} has invalid test_depth", str(evidence_path)))
        if str(record["evidence_level"]) not in EVIDENCE_LEVELS:
            issues.append(Issue("invalid-evidence-level", "evidence", f"{surface_id} has invalid evidence_level", str(evidence_path)))
        if not str(record["actual_result"]).strip():
            issues.append(Issue("empty-evidence-result", "evidence", f"{surface_id} has no actual_result", str(evidence_path)))

    for surface_id in sorted(expected_surfaces):
        if surface_id not in records_by_surface:
            issues.append(
                Issue("missing-evidence-record", "evidence", f"No evidence record for {surface_id}", str(evidence_path))
            )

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
            record for record in records_by_surface.get(surface_id, [])
            if str(record.get("run_id")) == run_id
            and str(record.get("status")) == status
            and str(record.get("test_depth")) == depth
            and str(record.get("evidence_level")) == level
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
        actual_logical == expected_logical and actual_surfaces == expected_surfaces
    )
    summary["execution_coverage_complete"] = (
        expected_surfaces == set(records_by_surface)
        and not any(issue.code in {"invalid-full-status", "missing-evidence-record"} for issue in issues)
    )
    latest_records = [
        records_by_surface[surface][-1]
        for surface in sorted(expected_surfaces)
        if surface in records_by_surface
    ]
    status_counts = Counter(str(record.get("status")) for record in latest_records)
    depth_counts = Counter(str(record.get("test_depth")) for record in latest_records)
    level_counts = Counter(str(record.get("evidence_level")) for record in latest_records)
    summary["status_counts"] = dict(status_counts)
    summary["test_depth_counts"] = dict(depth_counts)
    summary["evidence_level_counts"] = dict(level_counts)
    observed_levels = [level for level in EVIDENCE_LEVEL_ORDER if level in level_counts]
    summary["highest_evidence_level"] = observed_levels[-1] if observed_levels else "structural"
    summary["runtime_verified"] = bool(summary["execution_coverage_complete"] and latest_records)
    summary["e2e_pass_count"] = sum(
        record.get("status") == "live_pass" and record.get("test_depth") == "e2e"
        for record in latest_records
    )
    summary["live_conditional_count"] = status_counts.get("live_conditional", 0)
    summary["blocked_count"] = sum(record.get("status") == "blocked" for record in latest_records)
    summary["failed_count"] = sum(record.get("status") == "failed" for record in latest_records)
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
        summary_route_table, summary_route_values = route_column_values(
            contract_body(sections, mode, "30秒结论")
        )
        if not summary_route_table:
            issues.append(
                Issue(
                    "invalid-summary-route-table",
                    "30秒结论",
                    "The boundary summary needs a non-empty route column",
                    filename,
                )
            )
        for route in CAPABILITY_ROUTES:
            if route not in summary_route_values:
                issues.append(
                    Issue(
                        "missing-summary-route",
                        "30秒结论",
                        f"Missing summary route: {route}",
                        filename,
                    )
                )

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
) -> tuple[list[Issue], dict[str, object]]:
    root = Path(directory)
    issues: list[Issue] = []
    coverage_summary: dict[str, object] = {
        "inventory_complete": False,
        "execution_coverage_complete": False,
        "runtime_verified": False,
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
        issues.extend(validate_text(text, mode, filename))
    if coverage == "full":
        if target is None:
            issues.append(Issue("missing-target", "coverage", "Full coverage requires --target", str(root)))
        if evidence is None:
            issues.append(Issue("missing-evidence", "coverage", "Full coverage requires --evidence", str(root)))
        if target is not None and evidence is not None and all((root / name).is_file() for name in PACKAGE_FILES):
            full_issues, coverage_summary = validate_full_coverage(
                root,
                Path(target),
                Path(evidence),
            )
            issues.extend(full_issues)
    return issues, coverage_summary


def validate_package(
    directory: Path | str,
    *,
    target: Path | str | None = None,
    coverage: str = "structural",
    evidence: Path | str | None = None,
) -> list[Issue]:
    return evaluate_package(
        directory,
        target=target,
        coverage=coverage,
        evidence=evidence,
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
    scope_disclaimer = (
        "A valid full result proves inventory and execution-record alignment; it does not prove "
        "source truth, semantic quality, product success, production behavior, or real-user outcomes."
        if runtime_verified
        else "A valid result proves report structure only; it does not prove facts, MECE quality, "
        "runtime behavior, product success, or real-user outcomes."
    )
    payload = {
        "valid": not issues,
        "mode": args.mode,
        "path": str(args.path),
        "evidence_level": reported_evidence_level,
        "runtime_verified": runtime_verified,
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
