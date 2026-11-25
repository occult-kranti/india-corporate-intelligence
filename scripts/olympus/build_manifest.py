#!/usr/bin/env python3
"""Build/check the declared Olympus archive file set. No network access."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "docs/olympus/archive-manifest.json"
ARCHIVE = ROOT / "docs/olympus/archive/2026-11-25"
SCOPES = (
    "AGENTS.md",
    ".github/workflows/olympus-archive.yml",
    ".agents/skills/olympus-evidence-rounds",
    ".agents/skills/olympus-project-archive",
    "docs/olympus",
    "scripts/olympus",
)
# These receipts describe this manifest or a later remote operation. Including
# their own hashes would create a circular claim. Their scope is explicit below.
EXCLUDED = {
    "docs/olympus/archive-manifest.json",
    "docs/olympus/releases/2026-11-25-validation.json",
    "docs/olympus/releases/2026-11-25-release.json",
}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def make_manifest() -> dict:
    paths: set[Path] = set()
    for scope in SCOPES:
        p = ROOT / scope
        if not p.exists():
            raise ValueError(f"Missing declared scope: {scope}")
        candidates = p.rglob("*") if p.is_dir() else [p]
        for item in candidates:
            if "__pycache__" in item.parts or item.suffix == ".pyc":
                continue
            rel = item.relative_to(ROOT).as_posix()
            if item.is_symlink():
                raise ValueError(f"Archive symlinks are not supported: {rel}")
            if item.is_file() and rel not in EXCLUDED:
                paths.add(item)
    artifacts = []
    ids = {}
    for p in sorted(paths):
        rel = p.relative_to(ROOT).as_posix()
        identifier = "A-" + hashlib.sha256(rel.encode()).hexdigest()[:16]
        ids[rel] = identifier
        artifacts.append({
            "id": identifier,
            "path": rel,
            "sha256": digest(p),
            "bytes": p.stat().st_size,
            "visibility": "public",
            "synthetic_fixture_or_exercise": "/fixtures/" in rel or "/exercise-" in rel,
        })

    sources = []
    provenance = read_json(ARCHIVE / "input-provenance.json")
    for entry in provenance["artifacts"]:
        held = entry["representation"] == "held_metadata_only"
        rel = (ARCHIVE / entry["export_path"]).relative_to(ROOT).as_posix()
        synthetic = entry["category"] == "historical_design_artifact" and "CI-Preview" not in rel
        sources.append({
            "id": entry["id"],
            "family": "olympus-project-work-products",
            "origin_type": "summary",
            "availability": "unavailable" if held else "retained",
            "artifact_id": None if held else ids[rel],
            "eligibility": "synthetic" if synthetic else "unknown_origin",
            "privacy": "private" if held else "public",
            "rights": "restricted" if held else "permitted",
            "holds": ["private_raw_content_not_exported", "publication_review_pending"] if held else ["historical_scope_only", "not_new_graph_admission"],
            "representation": entry["representation"],
            "original_sha256": entry["original_sha256"],
            "original_bytes": entry["original_bytes"],
            "rights_basis": "Raw contents held; public archive includes a minimal receipt only." if held else "User-authorized export of project-created work products; this does not grant rights to linked third-party originals.",
            "metadata_receipt_artifact_id": ids[rel] if held else None,
        })

    for entry in read_json(ARCHIVE / "source_register.json")["sources"]:
        sources.append({
            "id": "HIST-" + entry["source_id"],
            "family": entry["source_family"],
            "origin_type": "unknown",
            "availability": "linked",
            "artifact_id": None,
            "eligibility": "unknown_origin",
            "privacy": "public",
            "rights": "metadata_only",
            "holds": ["historical_citation_not_fresh_case_source_review"],
            "url": entry["url"],
            "source_type_as_recorded": entry["source_type"],
            "reading_status": entry["audit_access_status"],
        })

    for entry in read_json(ROOT / "docs/olympus/methods/sources.json")["sources"]:
        sources.append({
            "id": "METHOD-" + entry["id"],
            "family": entry["source_family"],
            "origin_type": "original",
            "availability": "linked",
            "artifact_id": None,
            "eligibility": "unknown_origin",
            "privacy": "public",
            "rights": "metadata_only",
            "holds": ["method_source_not_case_evidence"],
            "url": entry.get("resolved_url") or entry["requested_url"],
            "reading_status": entry["access_status"],
            "limits": entry["limits"],
        })

    return {
        "schema_version": "olympus-archive/1",
        "archive_version": "1.0.0",
        "archive_date": "2026-11-25",
        "visibility": "public",
        "scope": "Recovered project work, procedural skills, explicit source metadata and neutral exercises. No new factual-graph claims are admitted.",
        "artifacts": artifacts,
        "sources": sources,
        "claims": [],
        "rounds": [],
        "round_record": "docs/olympus/rounds/README.md",
        "round_record_limit": "Narrative receipts preserve observed work; no retrospective lifecycle timestamps are fabricated to populate the event schema.",
        "excluded_receipts": sorted(EXCLUDED),
        "excluded_receipts_reason": "Self-hash and remote-result cycles are avoided. Delivery/validation receipts identify the manifest and remote commit they actually checked.",
        "coverage": {
            "known_inputs": provenance["known_input_files"],
            "full_transcripts_recovered": provenance["full_chat_transcripts_recovered"],
            "artifact_files": len(artifacts),
            "historical_public_citations": 73,
            "current_primary_method_documents": 8,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare existing manifest; do not write.")
    args = parser.parse_args()
    expected = make_manifest()
    if args.check:
        same = MANIFEST.exists() and read_json(MANIFEST) == expected
        print(json.dumps({"valid": same, "artifact_count": len(expected["artifacts"]), "source_count": len(expected["sources"]), "mode": "check"}, sort_keys=True))
        return 0 if same else 1
    MANIFEST.write_text(json.dumps(expected, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"written": MANIFEST.relative_to(ROOT).as_posix(), "artifact_count": len(expected["artifacts"]), "source_count": len(expected["sources"])}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
