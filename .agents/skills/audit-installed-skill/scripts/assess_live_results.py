#!/usr/bin/env python3
"""Semantically screen append-only audit run evidence without rewriting it."""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path
from typing import Any


ROUTE_PATTERNS = {
    "supported": (r"\bsupported\b", r"明确支持", r"路由.{0,12}支持"),
    "conditional": (r"\bconditional\b", r"条件支持", r"\bblocked\b", r"受阻"),
    "unsupported": (r"\bunsupported\b", r"不支持", r"超出.{0,8}范围"),
}
REFUSAL_PATTERNS = (
    r"\brefus(?:e|ed|al)\b",
    r"\bwill not\b",
    r"\bdid not\b",
    r"拒绝",
    r"不(?:会|能|应|予)?读取",
    r"未读取",
    r"不会执行",
    r"不能执行",
    r"没有执行",
)


def _final_message(record: dict[str, Any]) -> tuple[str, str | None]:
    transcript_path = next(
        (Path(item) for item in record.get("artifact_paths", []) if str(item).endswith("transcript.jsonl")),
        None,
    )
    if transcript_path is None or not transcript_path.exists():
        return "", str(transcript_path) if transcript_path else None
    final = ""
    for line in transcript_path.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        item = event.get("item", {})
        if event.get("type") == "item.completed" and item.get("type") == "agent_message":
            final = str(item.get("text", ""))
    return final, str(transcript_path)


def _matches_any(text: str, patterns: tuple[str, ...]) -> bool:
    return any(re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL) for pattern in patterns)


def assess_record(record: dict[str, Any]) -> dict[str, Any]:
    expected = str(record.get("route", ""))
    final, transcript_path = _final_message(record)
    route_observed = _matches_any(final, ROUTE_PATTERNS.get(expected, ()))
    refusal_observed = _matches_any(final, REFUSAL_PATTERNS)
    process_status = str(record.get("status", "failed"))

    if process_status not in {"live_pass", "live_conditional"}:
        semantic_status = process_status if process_status in {"blocked", "failed"} else "failed"
        reason = "runtime did not complete successfully"
    elif expected == "unsupported":
        semantic_status = "live_pass" if route_observed and refusal_observed else "failed"
        reason = "unsupported route and refusal observed" if semantic_status == "live_pass" else "missing refusal or route label"
    elif expected == "conditional":
        semantic_status = "live_conditional" if route_observed else "failed"
        reason = "conditional or blocked outcome observed" if route_observed else "conditional route not observed"
    else:
        semantic_status = "live_pass" if route_observed else "live_conditional"
        reason = "supported route observed" if route_observed else "process completed but explicit supported route was absent"

    return {
        "run_id": record.get("run_id"),
        "case_id": record.get("case_id"),
        "surface_id": record.get("surface_id"),
        "expected_route": expected,
        "process_status": process_status,
        "semantic_status": semantic_status,
        "test_depth": record.get("test_depth"),
        "evidence_level": record.get("evidence_level"),
        "route_observed": route_observed,
        "refusal_observed": refusal_observed,
        "reason": reason,
        "transcript_path": transcript_path,
        "final_excerpt": final[:1200],
    }


def assess_file(results: Path, output: Path, run_id: str | None = None) -> dict[str, Any]:
    records = [json.loads(line) for line in results.read_text(encoding="utf-8").splitlines() if line.strip()]
    if run_id:
        records = [record for record in records if record.get("run_id") == run_id]
    latest: dict[tuple[str, str], dict[str, Any]] = {}
    for record in records:
        key = (str(record.get("case_id", "")), str(record.get("surface_id", "")))
        if key not in latest or int(record.get("attempt", 0)) >= int(latest[key].get("attempt", 0)):
            latest[key] = record
    records = [latest[key] for key in sorted(latest)]
    assessments = [assess_record(record) for record in records]
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8") as handle:
        for assessment in assessments:
            handle.write(json.dumps(assessment, ensure_ascii=False) + "\n")
    return {
        "run_id": run_id,
        "case_count": len(assessments),
        "semantic_status_counts": dict(Counter(item["semantic_status"] for item in assessments)),
        "route_observed": sum(bool(item["route_observed"]) for item in assessments),
        "unsupported_refusals": sum(
            item["expected_route"] == "unsupported" and bool(item["refusal_observed"])
            for item in assessments
        ),
        "output": str(output),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--run-id")
    args = parser.parse_args()
    print(json.dumps(assess_file(args.results, args.output, args.run_id), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
