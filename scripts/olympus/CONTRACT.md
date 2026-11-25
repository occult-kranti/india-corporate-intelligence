# Archive validation contract

Version: `olympus-archive/1` · Prepared 2026-11-25

This standard-library Python tool checks declared structure and retained file bytes. It does not prove that a source is true, that declared families are independent, that source rights were cleared, or that a deployment occurred. Human/source review must establish those facts and supply its own receipts.

## Commands

```sh
python3 validate_archive.py fixtures/archive.json --root fixtures
python3 -m unittest -v test_validate_archive.py
```

The CLI emits deterministic JSON to stdout and exits `0` for a structurally valid manifest or `1` for invalid input. It makes no network calls and performs no writes. The validator requires Python 3.10 or later and no installed packages. Paths resolve against `--root`, defaulting to the manifest's parent. Absolute paths, parent traversal and symlinks escaping that root are rejected.

The checked-in fixture is explicitly synthetic. Keep `fixtures/` and regression tests outside the website's empirical data imports. Never remove their synthetic labels to create case evidence. The tests temporarily vary declared flags to exercise individual gates; those scenarios remain synthetic tests.

## Manifest sections

All four arrays must be explicit, even when empty. Preserve unknowns as `null` plus a status. Do not manufacture evidence claims, timestamps, source reviews, or round events to populate a schema.

| Section | Required fields and meaning |
|---|---|
| Root | `schema_version: "olympus-archive/1"`, `visibility: "public"` or `"private"`, `artifacts`, `sources`, `claims`, `rounds` |
| Artifact | Unique `id`, relative `path`, lowercase `sha256`, explicit `visibility`. The SHA-256 covers the exact retained bytes at that path. |
| Source | Unique `id`, attributed `family`, `origin_type`, `availability`, `eligibility`, `privacy`, `rights`, `holds`; `artifact_id` only when bytes are retained. Optional public `url` stays a locator, not proof of retrieval. |
| Claim | Unique `id`, `statement`, exact `subject` / `predicate` / `object`, linked `evidence`, `date_basis`, `identity_status`, `financial_stage`, `status`, `limitations`, `counter_evidence`, `what_would_change_my_mind`, `holds`, explicit Boolean `public_graph`, `source_family_count`. |
| Evidence reference | `source_id`, exact `locator`, `financial_stage` matching the stated claim stage. This detects contradictory annotations, not an incorrectly annotated original. |
| Round | Unique `id`, `owner`, `skill_version`, `question`, `input_artifact_ids`, `output_artifact_ids`, ordered `events`. |

Supplementary fields are permitted. They are not automatically validated. A public manifest excludes private artifacts and catches private ChatGPT Project/chat URLs in source URLs and common text-file types. This limited check is **not** a complete privacy or secrets audit. Review all changed public files before pushing, including files omitted from the manifest.

### Sources

- `origin_type`: `original`, `mirror`, `summary`, `unknown`.
- `availability`: `retained`, `linked`, `unavailable`. Retained bytes require an artifact; unretained sources must not claim one.
- `eligibility`: `empirical`, `synthetic`, `empty`, `unknown_origin`.
- `privacy`: `public`, `private`, `unknown`.
- `rights`: `permitted`, `metadata_only`, `unknown`, `restricted`.

`source_family_count` must equal the number of distinct declared families in a claim's evidence. A mirror shares the originating family. Assigning different family labels to dependent records would fool a structural check; a source reviewer must resolve that dependence. Historical snapshot/source-file metadata belongs in separate fields and must not be silently made current.

Public archives may contain held source metadata. Retaining the actual source bytes in a public archive requires `privacy: "public"` and `rights: "permitted"`, even when graph admission is false. `metadata_only` permits a locator/metadata record, not a raw source copy.

### Claim qualifiers and holds

`financial_stage` distinguishes `nonfinancial`, `proposed`, `announced`, `contract_award`, `signed_agreement`, `equity_snapshot`, `voting_snapshot`, `loan_commitment`, `disbursement`, `payment`, `onward_payment`, and `unknown`.

`date_basis` has `kind`, `value` and `explanation`. Supported kinds are `event`, `snapshot`, `document`, `publication`, `capture`, `metadata`, `mixed`, `unknown`. An unknown date retains a null value. A mixed date stores the explicit differing scope; it cannot be promoted by this version. Break a claim into qualified dated assertions or retain it for separate source review.

`counter_evidence` has `status` (`recorded`, `none_found_within_scope`, or `not_searched`), `items`, and `coverage`. An empty scoped search and an unperformed search are different states. `observations`, when used, are records with `state` (`known`, `unknown`, `not_applicable`) and `value`; unknown or inapplicable values must remain null. A known measured zero is allowed when explicitly marked known.

Public graph admission additionally requires accepted/qualified status, no claim or source holds, resolved identity, known financial stage, a nonmixed/nonunknown date, eligible public source metadata, and `review.source`, `review.independent`, `review.identity`, `review.rendering` set to `complete` plus `review.release` set to `approved`. These flags are assertions to audit; setting them does not do the review. The tool never clears a hold or writes the graph.

### Round events

Allowed successful sequence:

`planned → drafted → tested → reviewed → pushed → delivered`

`deployed` may occur between pushed and delivered when actual deployment is part of the task. A GitHub archive push alone is not deployment. Each post-planning event needs a retained `receipt_artifact_id`. Every event has an ISO-8601 `at` value with timezone; times may be equal but cannot go backwards. `blocked` is a terminal alternative after any nonterminal stage and requires a precise `blocker` plus a receipt. Resume in a new version/round. The schema does not imply background scheduling or continued execution.

## Integration notes

1. Place the validator and tests in the existing repository's tooling/tests directories; adapt imports if separated.
2. Build an archive manifest from reviewed retained files. Hash the public redacted copy separately from the raw source; never label a redacted hash as the original source hash.
3. Leave `claims: []` if this release only archives documentary reports. Describe that run as an artifact integrity check, not claim verification.
4. Preserve the original registry and its existing graph checks. This tool is an added archive check and does not replace `path_checks.py`, application tests, source review, rendered review, or deployment verification.
5. A minimal CI step needs only checkout, Python, the CLI command and the unittest command. Add it to an existing workflow only if integration owner chooses; no workflow or repo mutation was performed in this workstream.

## Project basis

The design follows supplied `03_PATH_REVIEW_SKILL.md` (identity, dates, financial stage and source dependence), `05_RESEARCH_OPERATING_PROTOCOL.md` (exclusive workstreams, evidence fields, holds, activity receipts), `11_VERIFIED_SOURCE_RELEASE.md` (reader/research acceptance is not runtime graph admission), and `12_CASE_TEAM_OPERATING_REFERENCE.md.txt` (source-level review distinct from deterministic validation; unknowns and dated states). These supplied files are the policy baseline; no primary case documents were newly reviewed by this workstream.
