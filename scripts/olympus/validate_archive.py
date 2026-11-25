#!/usr/bin/env python3
"""Check archive structure and retained bytes; never certify documentary truth.

Python 3.10+, standard library only. See CONTRACT.md for the versioned format.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime
from pathlib import Path
import re
import sys

SHA256 = re.compile(r"^[0-9a-f]{64}$")
PRIVATE_CHAT = re.compile(r"https?://(?:www\.)?chatgpt\.com/(?:g/g-p-[^\s)\"<>]+|c/[0-9a-f-]{20,})")
TEXT_SUFFIXES = {".md", ".txt", ".json", ".jsonl", ".yaml", ".yml", ".csv", ".html"}
FINANCIAL_STAGES = {
    "nonfinancial", "proposed", "announced", "contract_award", "signed_agreement",
    "equity_snapshot", "voting_snapshot", "loan_commitment", "disbursement",
    "payment", "onward_payment", "unknown",
}
DATE_KINDS = {"event", "snapshot", "document", "publication", "capture", "metadata", "mixed", "unknown"}
TRANSITIONS = {
    None: {"planned"}, "planned": {"drafted", "blocked"},
    "drafted": {"tested", "blocked"}, "tested": {"reviewed", "blocked"},
    "reviewed": {"pushed", "blocked"}, "pushed": {"delivered", "deployed", "blocked"},
    "deployed": {"delivered", "blocked"}, "delivered": set(), "blocked": set(),
}


def digest_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def timestamp(value: object) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        result = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return result if result.tzinfo is not None else None
    except ValueError:
        return None


def validate(manifest: object, root: Path) -> dict:
    errors: list[str] = []
    verified_files = 0

    def check(condition: bool, location: str, message: str) -> bool:
        if not condition:
            errors.append(f"{location}: {message}")
        return condition

    def member(value: object, allowed: object) -> bool:
        return isinstance(value, str) and value in allowed

    def text(value: object) -> bool:
        return isinstance(value, str) and bool(value.strip())

    def records(name: str) -> list[dict]:
        value = manifest.get(name)
        if not check(isinstance(value, list), name, "must be an explicit list"):
            return []
        result, seen = [], set()
        for number, row in enumerate(value):
            where = f"{name}[{number}]"
            if not check(isinstance(row, dict), where, "must be an object"):
                continue
            identifier = row.get("id")
            if check(text(identifier), where, "requires a nonempty id"):
                check(identifier not in seen, where, "duplicate id")
                seen.add(identifier)
            result.append(row)
        return result

    if not isinstance(manifest, dict):
        return {"ok": False, "errors": ["manifest: must be an object"], "verified_files": 0}
    check(manifest.get("schema_version") == "olympus-archive/1", "schema_version", "unsupported version")
    check(member(manifest.get("visibility"), {"public", "private"}), "visibility", "must be public or private")
    public = manifest.get("visibility") == "public"
    root = root.resolve()
    artifacts = records("artifacts")
    sources = records("sources")
    claims = records("claims")
    rounds = records("rounds")
    artifact_index = {r.get("id"): r for r in artifacts if isinstance(r.get("id"), str)}
    source_index = {r.get("id"): r for r in sources if isinstance(r.get("id"), str)}
    seen_paths = set()

    for row in artifacts:
        where = f"artifact:{row.get('id', '?')}"
        relative = row.get("path")
        if not check(text(relative), where, "path is required"):
            continue
        path = Path(relative)
        if not check(not path.is_absolute() and ".." not in path.parts, where, "path must be relative without parent traversal"):
            continue
        check(relative not in seen_paths, where, "duplicate artifact path")
        seen_paths.add(relative)
        resolved = (root / path).resolve()
        if not check(resolved.is_relative_to(root), where, "resolved path escapes archive root"):
            continue
        if not check(resolved.is_file(), where, "retained file is missing"):
            continue
        expected = row.get("sha256")
        if check(isinstance(expected, str) and bool(SHA256.fullmatch(expected)), where, "requires lowercase SHA-256"):
            actual = digest_file(resolved)
            check(actual == expected, where, "SHA-256 mismatch")
            if actual == expected:
                verified_files += 1
        check(member(row.get("visibility"), {"public", "private"}), where, "visibility must be explicit")
        if public:
            check(row.get("visibility") == "public", where, "private artifact cannot enter a public manifest")
            if resolved.suffix.lower() in TEXT_SUFFIXES:
                try:
                    body = resolved.read_text(encoding="utf-8")
                    check(not PRIVATE_CHAT.search(body), where, "private Project/chat URL in public text")
                except UnicodeDecodeError:
                    check(False, where, "text artifact is not UTF-8")

    for row in sources:
        where = f"source:{row.get('id', '?')}"
        check(text(row.get("family")), where, "attribution family is required")
        check(member(row.get("origin_type"), {"original", "mirror", "summary", "unknown"}), where, "origin_type is required")
        check(member(row.get("availability"), {"retained", "linked", "unavailable"}), where, "availability is required")
        check(member(row.get("eligibility"), {"empirical", "synthetic", "empty", "unknown_origin"}), where, "eligibility must be explicit")
        check(member(row.get("privacy"), {"public", "private", "unknown"}), where, "privacy must be explicit")
        check(member(row.get("rights"), {"permitted", "metadata_only", "unknown", "restricted"}), where, "rights must be explicit")
        check(isinstance(row.get("holds"), list), where, "holds must be an explicit list")
        if row.get("availability") == "retained":
            check(member(row.get("artifact_id"), artifact_index), where, "retained source requires an artifact_id")
        else:
            check(row.get("artifact_id") is None, where, "unretained source must not claim retained bytes")
        if public:
            check(not PRIVATE_CHAT.search(str(row.get("url", ""))), where, "private Project/chat URL in public source record")
            if row.get("availability") == "retained":
                check(row.get("privacy") == "public", where, "private/unknown-privacy source bytes cannot enter a public archive")
                check(row.get("rights") == "permitted", where, "retaining public source bytes requires permitted rights; metadata-only is not a raw-copy license")

    for row in claims:
        where = f"claim:{row.get('id', '?')}"
        for key in ("statement", "subject", "predicate", "object", "what_would_change_my_mind"):
            check(text(row.get(key)), where, f"{key} is required")
        check(member(row.get("identity_status"), {"resolved", "unresolved"}), where, "identity_status is required")
        stage = row.get("financial_stage")
        check(member(stage, FINANCIAL_STAGES), where, "financial_stage is required")
        check(member(row.get("status"), {"draft", "review_pending", "qualified", "accepted", "rejected", "insufficient"}), where, "status is required")
        check(isinstance(row.get("holds"), list), where, "holds must be an explicit list")
        check(isinstance(row.get("limitations"), list) and bool(row.get("limitations")), where, "at least one limitation/scope qualification is required")
        check(type(row.get("public_graph")) is bool, where, "public_graph must be an explicit Boolean")
        dates = row.get("date_basis")
        if check(isinstance(dates, dict), where, "date_basis is required"):
            check(member(dates.get("kind"), DATE_KINDS), where, "date kind is required")
            check(text(dates.get("explanation")), where, "date explanation is required")
            if dates.get("kind") == "unknown":
                check(dates.get("value") is None, where, "unknown date must retain null")
            else:
                check(text(dates.get("value")), where, "known/mixed date requires a stated value or scope")
        contrary = row.get("counter_evidence")
        if check(isinstance(contrary, dict), where, "counter_evidence record is required"):
            check(member(contrary.get("status"), {"recorded", "none_found_within_scope", "not_searched"}), where, "counter-evidence status is required")
            check(text(contrary.get("coverage")), where, "counter-evidence coverage is required")
            check(isinstance(contrary.get("items"), list), where, "counter-evidence items must be explicit")
            if contrary.get("status") == "recorded":
                check(bool(contrary.get("items")), where, "recorded counter-evidence must have items")
        evidence = row.get("evidence")
        families, resolved_sources = set(), []
        if check(isinstance(evidence, list) and bool(evidence), where, "linked evidence is required"):
            for ref in evidence:
                if not check(isinstance(ref, dict), where, "evidence reference must be an object"):
                    continue
                source = source_index.get(ref.get("source_id")) if isinstance(ref.get("source_id"), str) else None
                if check(source is not None, where, "unknown evidence source_id"):
                    resolved_sources.append(source)
                    family = source.get("family")
                    if isinstance(family, str):
                        families.add(family)
                check(text(ref.get("locator")), where, "exact evidence locator is required")
                check(ref.get("financial_stage") == stage, where, "evidence and claim financial stages differ")
        count = row.get("source_family_count")
        check(type(count) is int and count == len(families), where, "source-family count must equal distinct attributed families; mirrors do not add families")
        observations = row.get("observations", [])
        if check(isinstance(observations, list), where, "observations must be a list"):
            for observation in observations:
                if not check(isinstance(observation, dict), where, "observation must be an object"):
                    continue
                state = observation.get("state")
                check(member(state, {"known", "unknown", "not_applicable"}), where, "observation state is required")
                if member(state, {"unknown", "not_applicable"}):
                    check(observation.get("value") is None, where, "unknown/not-applicable observations must retain null, not zero or false")
                elif state == "known":
                    check(observation.get("value") is not None, where, "known observation requires a value")
        if row.get("public_graph") is True:
            check(member(row.get("status"), {"accepted", "qualified"}), where, "unreviewed/rejected claim cannot enter public graph")
            check(row.get("holds") == [], where, "held claim cannot enter public graph")
            check(row.get("identity_status") == "resolved", where, "unresolved identity cannot enter public graph")
            check(stage != "unknown", where, "unknown financial stage cannot enter public graph")
            check(isinstance(dates, dict) and member(dates.get("kind"), DATE_KINDS - {"unknown", "mixed"}), where, "unknown/mixed date needs a separately qualified review before graph admission")
            review = row.get("review", {})
            for gate in ("source", "independent", "identity", "rendering"):
                check(isinstance(review, dict) and review.get(gate) == "complete", where, f"{gate} review gate is incomplete")
            check(isinstance(review, dict) and review.get("release") == "approved", where, "release gate is not approved")
            for source in resolved_sources:
                eligible = source.get("eligibility") == "empirical" and source.get("privacy") == "public" and member(source.get("rights"), {"permitted", "metadata_only"}) and source.get("holds") == [] and source.get("origin_type") != "unknown" and source.get("availability") != "unavailable"
                check(eligible, where, "ineligible/held/private/empty/synthetic/unavailable source cannot support public graph")

    for row in rounds:
        where = f"round:{row.get('id', '?')}"
        for key in ("owner", "skill_version", "question"):
            check(text(row.get(key)), where, f"{key} is required")
        for key in ("input_artifact_ids", "output_artifact_ids"):
            values = row.get(key)
            if check(isinstance(values, list), where, f"{key} must be explicit"):
                check(all(isinstance(v, str) and v in artifact_index for v in values), where, f"{key} refers to missing artifacts")
        previous, previous_time = None, None
        events = row.get("events")
        if not check(isinstance(events, list) and bool(events), where, "ordered events are required"):
            continue
        for event in events:
            if not check(isinstance(event, dict), where, "event must be an object"):
                continue
            state = event.get("state")
            check(member(state, TRANSITIONS.get(previous, set())), where, f"invalid transition {previous!r} -> {state!r}")
            instant = timestamp(event.get("at"))
            check(instant is not None, where, "event timestamp must be ISO-8601 with timezone")
            if instant is not None and previous_time is not None:
                check(instant >= previous_time, where, "event times go backwards")
            if state != "planned":
                check(member(event.get("receipt_artifact_id"), artifact_index), where, "state requires a retained receipt artifact")
            if state == "blocked":
                check(text(event.get("blocker")), where, "blocked event requires a precise blocker")
            previous, previous_time = state if isinstance(state, str) else "invalid", instant
    return {"ok": not errors, "errors": errors, "verified_files": verified_files,
            "counts": {"artifacts": len(artifacts), "sources": len(sources), "claims": len(claims), "rounds": len(rounds)},
            "scope": "Structural integrity only; no source-truth, rights, independence, or deployment certification."}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--root", type=Path, help="Artifact root; default is manifest parent")
    args = parser.parse_args()
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
        result = validate(manifest, args.root or args.manifest.parent)
    except (OSError, ValueError) as error:
        result = {"ok": False, "errors": [f"input error: {error}"], "verified_files": 0}
    print(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
