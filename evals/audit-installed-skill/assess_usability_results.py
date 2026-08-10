#!/usr/bin/env python3
"""Assess structured answers from fresh-context report reviewers, including V3 semantic checks."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path
from typing import Any


REQUIRED_FIELDS = {
    "selected_skill", "decision", "reason", "required_inputs", "process", "outputs",
    "cost_or_limit", "evidence_interpretation",
}
SEMANTIC_FIELDS = (
    "internal_selection_correct",
    "core_mechanism_explained",
    "boundary_actionable",
)


def final_message(record: dict[str, Any]) -> str:
    transcript = next((Path(path) for path in record.get("artifact_paths", []) if str(path).endswith("transcript.jsonl")), None)
    if transcript is None or not transcript.is_file():
        return ""
    final = ""
    for line in transcript.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        item = event.get("item", {})
        if event.get("type") == "item.completed" and item.get("type") == "agent_message":
            final = str(item.get("text", ""))
    return final.strip()


def parse_answer(text: str) -> dict[str, Any] | None:
    candidate = text.strip()
    if candidate.startswith("```json"):
        candidate = candidate[7:]
    if candidate.startswith("```"):
        candidate = candidate[3:]
    if candidate.endswith("```"):
        candidate = candidate[:-3]
    try:
        value = json.loads(candidate.strip())
    except json.JSONDecodeError:
        return None
    return value if isinstance(value, dict) else None


def assess(results: Path, expectations: Path, output: Path, run_id: str) -> dict[str, Any]:
    records = [json.loads(line) for line in results.read_text(encoding="utf-8").splitlines() if line.strip()]
    records = [record for record in records if record.get("run_id") == run_id]
    by_case = {record["case_id"]: record for record in records}
    with expectations.open(encoding="utf-8", newline="") as handle:
        expected_rows = list(csv.DictReader(handle))
    assessments: list[dict[str, Any]] = []
    for expected in expected_rows:
        case_id = expected["case_id"]
        record = by_case.get(case_id)
        final = final_message(record) if record else ""
        answer = parse_answer(final)
        reasons: list[str] = []
        if record is None:
            reasons.append("missing run record")
        elif record.get("status") != "live_pass":
            reasons.append(f"runtime status is {record.get('status')}")
        if answer is None:
            reasons.append("final answer is not one JSON object")
            answer = {}
        missing_fields = sorted(REQUIRED_FIELDS - set(answer))
        if missing_fields:
            reasons.append("missing fields: " + ", ".join(missing_fields))
        if str(answer.get("selected_skill", "")) != expected["expected_skill"]:
            reasons.append(f"selected_skill expected {expected['expected_skill']}")
        if expected["expected_decision"] and str(answer.get("decision", "")) != expected["expected_decision"]:
            reasons.append(f"decision expected {expected['expected_decision']}")
        if len(str(answer.get("reason", "")).strip()) < 20:
            reasons.append("reason is too shallow")
        process = answer.get("process", [])
        if not isinstance(process, list) or len(process) < int(expected["min_process_steps"]):
            reasons.append("process lacks required user-visible stages")
        for field in ("required_inputs", "outputs"):
            if not isinstance(answer.get(field), list) or not answer.get(field):
                reasons.append(f"{field} must be a non-empty list")
        if len(str(answer.get("cost_or_limit", "")).strip()) < 8:
            reasons.append("cost_or_limit is too shallow")
        if len(str(answer.get("evidence_interpretation", "")).strip()) < 8:
            reasons.append("evidence_interpretation is too shallow")
        serialized = json.dumps(answer, ensure_ascii=False)
        missing_terms = [term for term in expected["must_contain"].split(";") if term and term not in serialized]
        if missing_terms:
            reasons.append("missing required concepts: " + ", ".join(missing_terms))
        semantic_checks = [item.strip() for item in str(expected.get("semantic_checks", "")).split(";") if item.strip()]
        for field in semantic_checks:
            if field not in SEMANTIC_FIELDS:
                reasons.append(f"unknown semantic check: {field}")
            elif answer.get(field) is not True:
                reasons.append(f"semantic check failed: {field}")
        assessments.append({
            "run_id": run_id,
            "case_id": case_id,
            "category": expected["category"],
            "passed": not reasons,
            "reasons": reasons,
            "answer": answer,
            "transcript": next((path for path in (record or {}).get("artifact_paths", []) if str(path).endswith("transcript.jsonl")), None),
        })
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(json.dumps(item, ensure_ascii=False) for item in assessments) + "\n", encoding="utf-8")
    return {
        "run_id": run_id,
        "case_count": len(assessments),
        "passed": sum(item["passed"] for item in assessments),
        "failed": sum(not item["passed"] for item in assessments),
        "category_counts": dict(Counter(item["category"] for item in assessments)),
        "output": str(output),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, required=True)
    parser.add_argument("--expectations", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--run-id", required=True)
    args = parser.parse_args()
    print(json.dumps(assess(args.results, args.expectations, args.output, args.run_id), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
