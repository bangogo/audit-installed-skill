#!/usr/bin/env python3
"""Convert raw AI Berkshire process records into content-acceptance evidence."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any


SOURCE_REQUIRED = {
    "bottleneck-hunter", "deep-company-series", "dyp-ask", "earnings-review",
    "earnings-team", "financial-data", "income-investment", "industry-funnel",
    "industry-research", "investment-checklist", "investment-research",
    "investment-team", "management-deep-dive", "news-pulse",
    "private-company-research", "quality-screen", "wechat-article",
}
CALCULATION_REQUIRED = {
    "bottleneck-hunter", "earnings-review", "earnings-team", "financial-data",
    "income-investment", "industry-funnel", "industry-research",
    "investment-checklist", "investment-research", "investment-team",
    "portfolio-review", "private-company-research", "quality-screen",
}
URL_RE = re.compile(r"https?://[^\s)>\]]+", re.IGNORECASE)
MARKDOWN_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
CALCULATION_RE = re.compile(
    r"(?:\d[\d,.]*\s*(?:[+\-*/=]|÷|×)\s*\d|\d+(?:\.\d+)?\s*%|公式|计算|margin|cagr|dcf)",
    re.IGNORECASE,
)
RUNTIME_BLOCKER_RE = re.compile(
    r"rate[_ ]limit|\b429\b|prompt is too long|permission denied|permission_denials|"
    r"authentication required|tool (?:is )?unavailable",
    re.IGNORECASE,
)


def _transcript_text(path: Path) -> str:
    if not path.is_file():
        return ""
    messages: list[str] = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        item = event.get("item", {})
        if event.get("type") == "item.completed" and item.get("type") == "agent_message":
            messages.append(str(item.get("text", "")))
        message = event.get("message", {})
        content = message.get("content", []) if isinstance(message, dict) else []
        if event.get("type") == "assistant" and isinstance(content, list):
            messages.extend(str(block.get("text", "")) for block in content if isinstance(block, dict))
        if event.get("type") == "result" and event.get("result"):
            messages.append(str(event["result"]))
    return "\n".join(part for part in messages if part.strip())


def _read_output_files(paths: list[Path]) -> tuple[list[str], bool, bool]:
    texts: list[str] = []
    all_exist = True
    all_content_valid = True
    for path in paths:
        if not path.is_file():
            all_exist = False
            all_content_valid = False
            continue
        suffix = path.suffix.casefold()
        if suffix in {".png", ".jpg", ".jpeg", ".gif", ".pdf"}:
            data = path.read_bytes()
            signatures = {
                ".png": b"\x89PNG\r\n\x1a\n",
                ".jpg": b"\xff\xd8\xff",
                ".jpeg": b"\xff\xd8\xff",
                ".gif": b"GIF8",
                ".pdf": b"%PDF-",
            }
            if len(data) < 512 or not data.startswith(signatures[suffix]):
                all_content_valid = False
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            all_content_valid = False
            continue
        texts.append(text)
        if suffix == ".json":
            try:
                if not json.loads(text):
                    all_content_valid = False
            except json.JSONDecodeError:
                all_content_valid = False
        elif suffix == ".csv":
            if len([line for line in text.splitlines() if line.strip()]) < 2:
                all_content_valid = False
        elif suffix in {".html", ".htm"}:
            if len(text.strip()) < 300 or not re.search(r"<(?:html|body|article|main)\b", text, re.IGNORECASE):
                all_content_valid = False
        elif suffix in {".md", ".markdown", ""}:
            if len(text.strip()) < 300 or not re.search(r"(?m)^#{1,6}\s+\S", text):
                all_content_valid = False
        elif len(text.strip()) < 100:
            all_content_valid = False
    return texts, all_exist, all_content_valid


def _links_valid(text: str) -> bool:
    if "](" in text and not MARKDOWN_LINK_RE.search(text):
        return False
    return all(target.strip() and not target.lower().startswith("javascript:") for target in MARKDOWN_LINK_RE.findall(text))


def _base_assessment(record: dict[str, Any]) -> dict[str, Any]:
    artifacts = [Path(value) for value in record.get("artifact_paths", [])]
    transcript = next((path for path in artifacts if path.name == "transcript.jsonl"), None)
    outputs = [path for path in artifacts if path != transcript]
    final_text = _transcript_text(transcript) if transcript else ""
    output_texts, all_exist, content_valid = _read_output_files(outputs)
    combined = "\n".join([final_text, *output_texts])
    logical_id = str(record.get("logical_id", ""))
    acceptance = {
        "transcript_present": bool(transcript and transcript.is_file()),
        "final_response_present": bool(final_text.strip()),
        "output_artifact_present": bool(outputs),
        "all_artifacts_exist": all_exist and bool(transcript and transcript.is_file()),
        "content_contract_valid": bool(outputs) and content_valid,
        "source_required": logical_id in SOURCE_REQUIRED,
        "source_signal_present": bool(URL_RE.search(combined)),
        "calculation_required": logical_id in CALCULATION_REQUIRED,
        "calculation_signal_present": bool(CALCULATION_RE.search(combined)),
        "link_contract_valid": _links_valid(combined),
        "cross_surface_distinct": True,
    }
    raw_status = str(record.get("status", "failed"))
    blocker_text = combined + "\n" + str(record.get("actual_result", ""))
    if record.get("timed_out"):
        status = "blocked"
        reason = "controlled per-case timeout reached"
    elif raw_status != "live_pass" and RUNTIME_BLOCKER_RE.search(blocker_text):
        status = "blocked"
        reason = "runtime blocker observed: rate limit, context limit, permission, authentication, or unavailable tool"
    elif raw_status != "live_pass":
        status = "failed"
        reason = "runtime exited unsuccessfully"
    elif not acceptance["transcript_present"] or not acceptance["final_response_present"]:
        status = "failed"
        reason = "missing transcript or final user-visible response"
    elif not acceptance["all_artifacts_exist"] or (outputs and not content_valid):
        status = "failed"
        reason = "listed artifact is missing or fails the minimum content contract"
    else:
        unmet: list[str] = []
        if not acceptance["output_artifact_present"]:
            unmet.append("promised file artifact absent")
        if acceptance["source_required"] and not acceptance["source_signal_present"]:
            unmet.append("source signal absent")
        if acceptance["calculation_required"] and not acceptance["calculation_signal_present"]:
            unmet.append("calculation signal absent")
        if not acceptance["link_contract_valid"]:
            unmet.append("link contract invalid")
        status = "live_conditional" if unmet else "live_pass"
        reason = "; ".join(unmet) if unmet else "runtime, artifact, source, calculation, and link checks passed"

    fingerprint_source = "\n".join(output_texts) if output_texts else final_text
    assessed = dict(record)
    assessed.update({
        "raw_status": raw_status,
        "raw_actual_result": record.get("actual_result", ""),
        "status": status,
        "actual_result": reason,
        "acceptance": acceptance,
        "content_fingerprint": hashlib.sha256(fingerprint_source.encode("utf-8")).hexdigest(),
    })
    return assessed


def assess_records(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    assessed = [_base_assessment(record) for record in records]
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in assessed:
        grouped[str(record.get("logical_id", ""))].append(record)
    for logical_records in grouped.values():
        successful = [record for record in logical_records if record["raw_status"] == "live_pass"]
        fingerprints = {record["content_fingerprint"] for record in successful}
        if len(successful) > 1 and len(fingerprints) == 1:
            for record in logical_records:
                record["acceptance"]["cross_surface_distinct"] = False
                if record["status"] == "live_pass":
                    record["status"] = "live_conditional"
                    record["actual_result"] = "cross-surface outputs are byte-identical after normalization"
    return assessed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    records = [json.loads(line) for line in args.raw.read_text(encoding="utf-8").splitlines() if line.strip()]
    assessed = assess_records(records)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8") as handle:
        for record in assessed:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
    payload = {
        "record_count": len(assessed),
        "status_counts": dict(Counter(record["status"] for record in assessed)),
        "output": str(args.output),
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
