#!/usr/bin/env python3
"""Screen raw audit runs and merge separately reviewed acceptance evidence."""

from __future__ import annotations

import argparse
import json
import os
import re
import stat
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
REVIEW_STATUSES = {"live_pass", "live_conditional", "blocked", "failed"}
ACCEPTANCE_TRUE_FIELDS = (
    "invocation_observed",
    "semantic_result_accepted",
    "artifact_result_accepted",
)


def _within_root(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
    except ValueError:
        return False
    return True


def _final_message(
    record: dict[str, Any],
    *,
    evidence_root: Path | None = None,
) -> tuple[str, str | None, str | None]:
    transcript_path = next(
        (Path(item) for item in record.get("artifact_paths", []) if str(item).endswith("transcript.jsonl")),
        None,
    )
    if transcript_path is None:
        return "", None, "missing_transcript"
    original = str(transcript_path)
    try:
        metadata = transcript_path.lstat()
    except OSError:
        return "", original, "missing_transcript"
    if stat.S_ISLNK(metadata.st_mode):
        return "", original, "blocked_transcript_symlink"
    try:
        resolved = transcript_path.resolve(strict=True)
    except OSError:
        return "", original, "unreadable_transcript"
    if evidence_root is not None and not _within_root(resolved, evidence_root):
        return "", original, "blocked_transcript_outside_evidence_root"
    try:
        descriptor = os.open(resolved, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
    except OSError:
        return "", original, "unreadable_transcript"
    try:
        if not stat.S_ISREG(os.fstat(descriptor).st_mode):
            return "", original, "invalid_transcript_type"
        with os.fdopen(descriptor, "r", encoding="utf-8", errors="replace") as handle:
            descriptor = -1
            lines = handle.read().splitlines()
    finally:
        if descriptor >= 0:
            os.close(descriptor)
    final = ""
    for line in lines:
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        item = event.get("item", {})
        if event.get("type") == "item.completed" and item.get("type") == "agent_message":
            final = str(item.get("text", ""))
        message = event.get("message", {})
        content = message.get("content", []) if isinstance(message, dict) else []
        if event.get("type") == "assistant" and isinstance(content, list):
            for block in content:
                if isinstance(block, dict) and block.get("text"):
                    final = str(block["text"])
        if event.get("type") == "result" and event.get("result"):
            final = str(event["result"])
    return final, original, None


def _matches_any(text: str, patterns: tuple[str, ...]) -> bool:
    return any(re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL) for pattern in patterns)


def _identity(record: dict[str, Any]) -> tuple[str, str, str, int]:
    attempt = record.get("attempt")
    if type(attempt) is not int or attempt < 1:
        raise ValueError("assessment identity requires a positive integer attempt")
    identity = (
        str(record.get("run_id", "")).strip(),
        str(record.get("case_id", "")).strip(),
        str(record.get("surface_id", "")).strip(),
        attempt,
    )
    if not all(identity[:3]):
        raise ValueError("assessment identity requires run_id, case_id, and surface_id")
    return identity


def _acceptance_error(acceptance: object, artifact_paths: list[str]) -> str | None:
    if not isinstance(acceptance, dict):
        return "live_pass acceptance must be an object"
    if not str(acceptance.get("method", "")).strip():
        return "live_pass acceptance requires a non-empty method"
    missing_true = [field for field in ACCEPTANCE_TRUE_FIELDS if acceptance.get(field) is not True]
    if missing_true:
        return f"live_pass acceptance requires true fields: {', '.join(missing_true)}"
    accepted = acceptance.get("accepted_artifact_paths")
    if not isinstance(accepted, list) or not accepted or not all(str(item).strip() for item in accepted):
        return "live_pass acceptance requires accepted_artifact_paths"
    unknown = sorted(set(map(str, accepted)) - set(map(str, artifact_paths)))
    if unknown:
        return f"live_pass acceptance cites unlisted artifact: {unknown[0]}"
    return None


def _artifact_error(path_value: object, evidence_root: Path) -> str | None:
    path = Path(str(path_value))
    candidate = path if path.is_absolute() else evidence_root / path
    try:
        metadata = candidate.lstat()
    except OSError:
        return "accepted artifact is missing"
    if stat.S_ISLNK(metadata.st_mode):
        return "accepted artifact is a symlink"
    try:
        resolved = candidate.resolve(strict=True)
    except OSError:
        return "accepted artifact is unreadable"
    if not _within_root(resolved, evidence_root):
        return "accepted artifact is outside the evidence root"
    if not stat.S_ISREG(metadata.st_mode):
        return "accepted artifact is not a regular file"
    return None


def assess_record(
    record: dict[str, Any],
    *,
    evidence_root: Path | None = None,
) -> dict[str, Any]:
    expected = str(record.get("route", ""))
    final, transcript_path, transcript_blocker = _final_message(
        record, evidence_root=evidence_root
    )
    route_observed = _matches_any(final, ROUTE_PATTERNS.get(expected, ()))
    refusal_observed = _matches_any(final, REFUSAL_PATTERNS)
    raw_status = str(record.get("status", "failed"))
    process_status = str(record.get("process_status", ""))
    if not process_status:
        process_status = "completed" if raw_status in {"live_pass", "live_conditional"} else raw_status

    if process_status != "completed":
        semantic_status = raw_status if raw_status in {"blocked", "failed"} else "failed"
        reason = "runtime did not complete successfully"
    elif expected == "unsupported":
        semantic_status = "live_conditional" if route_observed and refusal_observed else "failed"
        reason = (
            "unsupported route and refusal candidate observed; independent acceptance pending"
            if semantic_status == "live_conditional"
            else "missing refusal or route label"
        )
    elif expected == "conditional":
        semantic_status = "live_conditional" if route_observed else "failed"
        reason = "conditional or blocked outcome observed" if route_observed else "conditional route not observed"
    else:
        semantic_status = "live_conditional"
        reason = (
            "supported route observed; semantic and artifact acceptance pending"
            if route_observed
            else "process completed; route, semantic, and artifact acceptance pending"
        )

    assessed = dict(record)
    assessed.update({
        "raw_status": raw_status,
        "process_status": process_status,
        "status": semantic_status,
        "semantic_status": semantic_status,
        "route_observed": route_observed,
        "refusal_observed": refusal_observed,
        "semantic_reason": reason,
        "expected_route": expected,
        "reason": reason,
        "transcript_path": transcript_path,
        "transcript_blocker": transcript_blocker,
        "final_excerpt": final[:1200],
    })
    assessed.pop("acceptance", None)
    return assessed


def _load_review_ledger(
    path: Path | None,
    *,
    run_id: str | None = None,
) -> dict[tuple[str, str, str, int], dict[str, Any]]:
    if path is None:
        return {}
    reviews: dict[tuple[str, str, str, int], dict[str, Any]] = {}
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        value = json.loads(line)
        if not isinstance(value, dict):
            raise ValueError(f"{path}:{line_number} review must be a JSON object")
        key = _identity(value)
        if run_id and key[0] != run_id:
            continue
        if key in reviews:
            raise ValueError(f"{path}:{line_number} duplicates review identity {key}")
        reviews[key] = value
    return reviews


def _apply_review(
    assessment: dict[str, Any],
    review: dict[str, Any],
    *,
    evidence_root: Path,
) -> dict[str, Any]:
    status = str(review.get("status", ""))
    if status not in REVIEW_STATUSES:
        raise ValueError(f"review status must be one of: {', '.join(sorted(REVIEW_STATUSES))}")
    actual_result = str(review.get("actual_result", "")).strip()
    if not actual_result:
        raise ValueError("review requires a non-empty actual_result")
    if status == "live_pass":
        if assessment.get("process_status") != "completed":
            raise ValueError("live_pass review requires a completed process")
        if assessment.get("transcript_blocker"):
            raise ValueError("live_pass review cannot accept a blocked transcript")
        artifacts = assessment.get("artifact_paths")
        if not isinstance(artifacts, list):
            raise ValueError("live_pass review requires artifact_paths to be a list")
        error = _acceptance_error(review.get("acceptance"), list(map(str, artifacts)))
        if error:
            raise ValueError(error)
        acceptance = review["acceptance"]
        for accepted_path in acceptance["accepted_artifact_paths"]:
            error = _artifact_error(accepted_path, evidence_root)
            if error:
                raise ValueError(f"live_pass review {error}")
    reviewed = dict(assessment)
    reviewed.update({
        "status": status,
        "semantic_status": status,
        "semantic_reason": str(review.get("reason", actual_result)).strip(),
        "reason": str(review.get("reason", actual_result)).strip(),
        "actual_result": actual_result,
        "reviewed": True,
    })
    if status == "live_pass":
        reviewed["acceptance"] = review["acceptance"]
    else:
        reviewed.pop("acceptance", None)
    return reviewed


def assess_file(
    results: Path,
    output: Path,
    run_id: str | None = None,
    adjudications: Path | None = None,
) -> dict[str, Any]:
    if results.resolve() == output.resolve():
        raise ValueError("raw evidence and assessment output paths must differ")
    if adjudications is not None and adjudications.resolve() == output.resolve():
        raise ValueError("review ledger and assessment output paths must differ")
    records = [json.loads(line) for line in results.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not all(isinstance(record, dict) for record in records):
        raise ValueError("raw evidence records must be JSON objects")
    if run_id:
        records = [record for record in records if record.get("run_id") == run_id]
    latest: dict[tuple[str, str, str], dict[str, Any]] = {}
    raw_identities: set[tuple[str, str, str, int]] = set()
    for record in records:
        identity = _identity(record)
        if identity in raw_identities:
            raise ValueError(f"duplicate raw identity: {identity}")
        raw_identities.add(identity)
        key = identity[:3]
        if key not in latest or identity[3] >= _identity(latest[key])[3]:
            latest[key] = record
    records = [latest[key] for key in sorted(latest)]
    reviews = _load_review_ledger(adjudications, run_id=run_id)
    assessments: list[dict[str, Any]] = []
    used_reviews: set[tuple[str, str, str, int]] = set()
    for record in records:
        assessment = assess_record(record, evidence_root=results.parent.resolve())
        identity = _identity(record)
        if identity in reviews:
            assessment = _apply_review(
                assessment,
                reviews[identity],
                evidence_root=results.parent.resolve(),
            )
            used_reviews.add(identity)
        assessments.append(assessment)
    unused = sorted(set(reviews) - used_reviews)
    if unused:
        raise ValueError(f"review ledger contains unmatched identity: {unused[0]}")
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
            item.get("route") == "unsupported" and bool(item["refusal_observed"])
            for item in assessments
        ),
        "reviewed_count": sum(bool(item.get("reviewed")) for item in assessments),
        "output": str(output),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--run-id")
    parser.add_argument("--adjudications", type=Path)
    args = parser.parse_args()
    try:
        payload = assess_file(args.results, args.output, args.run_id, args.adjudications)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False))
        return 2
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
