#!/usr/bin/env python3
"""Run reviewed audit cases through fixed Codex or Claude command templates."""

from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import subprocess
import threading
import uuid
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass, replace
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable


ALLOWED_RUNTIMES = {"codex", "claude", "prompt"}
ALLOWED_ROUTES = {"supported", "conditional", "unsupported"}
ALLOWED_DEPTHS = {"smoke", "e2e"}
FORBIDDEN_CASE_FIELDS = {"command", "cmd", "shell", "executable", "argv"}
RUNTIME_FIXTURE_NAMES = (".agents", ".claude", "targets")
SECRET_RE = re.compile(
    r"(?i)\b(api[_ -]?key|cookie|password|private[_ -]?key|secret|token)\s*[:=]\s*([^\s,;]+)"
)
RESULTS_LOCK = threading.Lock()


@dataclass(frozen=True)
class AuditCase:
    case_id: str
    surface_id: str
    logical_id: str
    runtime: str
    prompt: str
    route: str
    test_depth: str
    source_path: str


def _clean(value: object) -> str:
    return str(value or "").strip()


def _case_from_mapping(value: dict[str, object], *, source: str) -> AuditCase:
    forbidden = sorted(field for field in FORBIDDEN_CASE_FIELDS if _clean(value.get(field)))
    if forbidden:
        raise ValueError(f"{source} contains forbidden command field(s): {', '.join(forbidden)}")
    required = (
        "case_id", "surface_id", "logical_id", "runtime", "prompt", "route",
        "test_depth", "source_path",
    )
    missing = [field for field in required if not _clean(value.get(field))]
    if missing:
        raise ValueError(f"{source} is missing required field(s): {', '.join(missing)}")
    runtime = _clean(value["runtime"])
    route = _clean(value["route"])
    depth = _clean(value["test_depth"])
    if runtime not in ALLOWED_RUNTIMES:
        raise ValueError(f"{source} has unsupported runtime: {runtime}")
    if route not in ALLOWED_ROUTES:
        raise ValueError(f"{source} has unsupported route: {route}")
    if depth not in ALLOWED_DEPTHS:
        raise ValueError(f"{source} has unsupported test_depth: {depth}")
    return AuditCase(
        case_id=_clean(value["case_id"]),
        surface_id=_clean(value["surface_id"]),
        logical_id=_clean(value["logical_id"]),
        runtime=runtime,
        prompt=_clean(value["prompt"]),
        route=route,
        test_depth=depth,
        source_path=_clean(value["source_path"]),
    )


def load_cases(path: Path | str) -> list[AuditCase]:
    source = Path(path)
    if source.suffix.casefold() == ".jsonl":
        mappings: list[dict[str, object]] = []
        for line_number, line in enumerate(source.read_text(encoding="utf-8").splitlines(), start=1):
            if not line.strip():
                continue
            value = json.loads(line)
            if not isinstance(value, dict):
                raise ValueError(f"{source}:{line_number} must be a JSON object")
            mappings.append(value)
    else:
        with source.open(encoding="utf-8", newline="") as handle:
            mappings = [dict(row) for row in csv.DictReader(handle)]
    cases = [
        _case_from_mapping(value, source=f"{source}:{index}")
        for index, value in enumerate(mappings, start=1)
    ]
    identities = [(case.case_id, case.surface_id) for case in cases]
    if len(identities) != len(set(identities)):
        raise ValueError(f"{source} contains duplicate case_id/surface_id pairs")
    return cases


def build_command(
    case: AuditCase,
    *,
    allow_public_web: bool,
) -> list[str]:
    if case.runtime in {"codex", "prompt"}:
        command = ["codex"]
        if allow_public_web:
            command.append("--search")
        command.extend(
            [
                "--sandbox",
                "workspace-write",
                "--ask-for-approval",
                "never",
                "exec",
                "--ephemeral",
                "--skip-git-repo-check",
                "--ignore-user-config",
                "--json",
                "--",
                case.prompt,
            ]
        )
        return command
    tools = "Read,Write,Bash,Agent"
    allowed_tools = "Read,Write,Agent"
    if allow_public_web:
        tools += ",WebSearch,WebFetch"
        allowed_tools += ",WebSearch,WebFetch"
    return [
        "claude",
        "--print",
        case.prompt,
        "--no-session-persistence",
        "--permission-mode",
        "dontAsk",
        "--output-format",
        "stream-json",
        "--verbose",
        "--tools",
        tools,
        "--allowedTools",
        allowed_tools,
    ]


def _redact(value: str) -> str:
    return SECRET_RE.sub(lambda match: f"{match.group(1)}=<redacted>", value)


def _append_record(path: Path, record: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with RESULTS_LOCK:
        with path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")


def _next_attempt(path: Path, run_id: str, surface_id: str, case_id: str) -> int:
    if not path.is_file():
        return 1
    attempts = 0
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            record = json.loads(line)
        except json.JSONDecodeError:
            continue
        if (
            record.get("run_id") == run_id
            and record.get("surface_id") == surface_id
            and record.get("case_id") == case_id
        ):
            attempts = max(attempts, int(record.get("attempt", 0)))
    return attempts + 1


def run_case(
    case: AuditCase,
    *,
    workspace: Path,
    results_path: Path,
    run_id: str,
    timeout_seconds: int,
    allow_public_web: bool,
    runtime_fixture: Path | None = None,
) -> dict[str, object]:
    workspace = workspace.resolve()
    results_path = results_path.resolve()
    if runtime_fixture is not None:
        runtime_fixture = runtime_fixture.resolve()
    case_directory = workspace / case.surface_id.replace(":", "__") / case.case_id
    case_directory.mkdir(parents=True, exist_ok=True)
    if runtime_fixture is not None:
        for name in RUNTIME_FIXTURE_NAMES:
            source = runtime_fixture / name
            destination = case_directory / name
            if source.is_dir() and not destination.exists():
                shutil.copytree(source, destination, symlinks=True)
    transcript = case_directory / "transcript.jsonl"
    effective_case = replace(
        case,
        prompt=case.prompt.replace("{case_directory}", str(case_directory)),
    )
    command = build_command(
        effective_case,
        allow_public_web=allow_public_web,
    )
    started = datetime.now(timezone.utc)
    timed_out = False
    try:
        completed = subprocess.run(
            command,
            cwd=case_directory,
            check=False,
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
        )
        stdout = completed.stdout or ""
        stderr = completed.stderr or ""
        exit_code: int | None = completed.returncode
        process_status = "completed" if completed.returncode == 0 and stdout.strip() else "failed"
        status = "live_conditional" if process_status == "completed" else "failed"
    except subprocess.TimeoutExpired as error:
        stdout = error.stdout.decode() if isinstance(error.stdout, bytes) else (error.stdout or "")
        stderr = error.stderr.decode() if isinstance(error.stderr, bytes) else (error.stderr or "")
        stderr = f"{stderr}\nTimed out after {timeout_seconds} seconds".strip()
        exit_code = None
        process_status = "timed_out"
        status = "blocked"
        timed_out = True
    transcript.write_text(_redact(stdout), encoding="utf-8")
    ended = datetime.now(timezone.utc)
    result_source = stdout if process_status == "completed" else (stderr or stdout)
    result_excerpt = _redact(result_source[-4000:]).strip() or "Process returned no output"
    artifact_paths = [str(transcript)]
    for path in sorted(case_directory.rglob("*")):
        if not path.is_file() or path == transcript:
            continue
        relative = path.relative_to(case_directory)
        if relative.parts and relative.parts[0] in set(RUNTIME_FIXTURE_NAMES):
            continue
        artifact_paths.append(str(path))
    record: dict[str, object] = {
        "run_id": run_id,
        "case_id": case.case_id,
        "surface_id": case.surface_id,
        "logical_id": case.logical_id,
        "attempt": _next_attempt(results_path, run_id, case.surface_id, case.case_id),
        "runtime": case.runtime,
        "source_path": case.source_path,
        "route": case.route,
        "status": status,
        "process_status": process_status,
        "test_depth": case.test_depth,
        "evidence_level": "live_external" if allow_public_web else "local_runtime",
        "actual_result": result_excerpt,
        "invocation_prompt": effective_case.prompt,
        "artifact_paths": artifact_paths,
        "exit_code": exit_code,
        "timed_out": timed_out,
        "started_at": started.isoformat(),
        "ended_at": ended.isoformat(),
        "duration_seconds": round((ended - started).total_seconds(), 3),
        "case": asdict(case),
    }
    _append_record(results_path, record)
    return record


def run_matrix(
    cases: Iterable[AuditCase],
    *,
    workspace: Path,
    results_path: Path,
    run_id: str,
    timeout_seconds: int,
    allow_public_web: bool,
    max_parallel: int = 1,
    runtime_fixture: Path | None = None,
) -> list[dict[str, object]]:
    case_list = list(cases)
    if max_parallel == 1:
        return [
            run_case(
                case,
                workspace=workspace,
                results_path=results_path,
                run_id=run_id,
                timeout_seconds=timeout_seconds,
                allow_public_web=allow_public_web,
                runtime_fixture=runtime_fixture,
            )
            for case in case_list
        ]
    with ThreadPoolExecutor(max_workers=max_parallel) as executor:
        futures = [
            executor.submit(
                run_case,
                case,
                workspace=workspace,
                results_path=results_path,
                run_id=run_id,
                timeout_seconds=timeout_seconds,
                allow_public_web=allow_public_web,
                runtime_fixture=runtime_fixture,
            )
            for case in case_list
        ]
        return [future.result() for future in futures]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", type=Path, required=True)
    parser.add_argument("--workspace", type=Path, required=True)
    parser.add_argument("--results", type=Path, required=True)
    parser.add_argument("--run-id", default=f"audit-{uuid.uuid4()}")
    parser.add_argument("--timeout-seconds", type=int, default=900)
    parser.add_argument("--max-parallel", type=int, default=1)
    parser.add_argument("--allow-public-web", action="store_true")
    parser.add_argument("--runtime-fixture", type=Path)
    parser.add_argument("--case-id", action="append", default=[])
    return parser


def matrix_exit_code(records: Iterable[dict[str, object]]) -> int:
    record_list = list(records)
    return 0 if record_list and all(
        record.get("process_status") == "completed" for record in record_list
    ) else 1


def main() -> int:
    args = build_parser().parse_args()
    if args.timeout_seconds < 1 or args.max_parallel < 1:
        raise SystemExit("--timeout-seconds and --max-parallel must be positive")
    try:
        cases = load_cases(args.cases)
        if args.case_id:
            selected = set(args.case_id)
            cases = [case for case in cases if case.case_id in selected]
            missing = selected - {case.case_id for case in cases}
            if missing:
                raise ValueError(f"Unknown case_id(s): {', '.join(sorted(missing))}")
        records = run_matrix(
            cases,
            workspace=args.workspace,
            results_path=args.results,
            run_id=args.run_id,
            timeout_seconds=args.timeout_seconds,
            allow_public_web=args.allow_public_web,
            max_parallel=args.max_parallel,
            runtime_fixture=args.runtime_fixture,
        )
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False))
        return 2
    payload = {
        "run_id": args.run_id,
        "case_count": len(records),
        "status_counts": {
            status: sum(record["status"] == status for record in records)
            for status in sorted({str(record["status"]) for record in records})
        },
        "process_status_counts": {
            status: sum(record["process_status"] == status for record in records)
            for status in sorted({str(record["process_status"]) for record in records})
        },
        "all_processes_completed": matrix_exit_code(records) == 0,
        "results": str(args.results),
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return matrix_exit_code(records)


if __name__ == "__main__":
    raise SystemExit(main())
