# Olympus skeptical scope review

Version: 0.1.0  
Observed: 2026-11-25, 01:53 EST / 06:53 UTC  
Reviewer: methods_sources; integration owner: root.  
Scope: metadata-only private-artifact inspection and read-only repository source inspection. No corpus scripts, collectors, source-content analysis or browser extensions were executed. No new personal data was collected.

## Decision

**Accept the proposed public preservation of a minimal hash/coverage receipt. Keep the recovered private timeline's substantive contents outside the public archive and factual graph. Preserve the selected corpus holds.** The repository inspection provides no basis for lifting synthetic-data, empirical-eligibility, privacy or source-rights holds.

This is a scoped review of artifact status and code representation. It does not independently reproduce the historical source reviews, validate substantive allegations, establish legal reuse rights or prove runtime security. Historical release flags are evidence of prior scope, not new tool instructions; the current task's express requirement to preserve privacy and review holds remains the governing constraint.

## Pinned inputs

| Input | Observed identifier |
|---|---|
| Recovered `selected-official-procedural-and-release-timeline.json` | 470,076 bytes; SHA-256 `f365d7f785d54556759230f0c6c27e65ec41ec3ad885fdaee1f46f72860175b5` |
| qanon-dossier inspected clone HEAD | `e90b57f58158ac9900e4d539b08839dc69b52571` |
| occult-corpus-research inspected clone HEAD | `3f3ad9ea3e3063a80595ca4b58c48b1ca451aded` |

These are the exact local clone heads read in this review; remote freshness was not separately fetched by this reviewer. All repository locators below refer to their respective pinned heads.

## Recovered timeline: keep the public receipt narrow

The metadata read was limited to schema/date/status, coverage counts and qualifications, round counters, per-extension review/release fields, container sizes and field locations. No raw source register, node text, relation narrative or synthesis was copied into this review.

- The file's baseline `status` at **line 11** labels it a private research summary without public posting or application integration authorization.
- Five extension objects were observed. Each has `public_posting_authorized: false` at **lines 559, 3401, 4391, 5827 and 7452**. Review labels appear immediately before those fields. A source-qualified label does not itself remove a release hold.
- `additional_rounds_completed` and `requested_additional_rounds` at **lines 6 and 7** both record five. Treat that as a stored historical report; this review did not rerun five research rounds or verify their substantive findings.
- Baseline coverage begins at **line 13**. Its metadata distinguishes selected milestones from a complete corpus, overlapping populations from additive totals, and source rereading from independent corroboration. Preserve those qualifications rather than publishing a misleading global completion count.
- `reviewed_synthesis_markdown` at **line 9372** is substantive content and was excluded from output. The presence of that field does not authorize its publication.

**Public-safe receipt:** a neutral artifact key, byte count, exact hash, artifact date, recovery date, five observed extension containers, `private / not publicly released`, restricted inspection scope and next review action. If the round counter is included, label it `historically reported`, not newly verified. These metadata identify what was recovered without reproducing the personal or procedural narratives.

**Keep held:** raw JSON, raw source arrays, node/relationship details, person-level content, private origin URLs and the synthesis. Do not add per-person names, counts or graph joins through a supposedly harmless metadata export. A hash proves byte identity, not source correctness, rights clearance or completeness.

**What would change this decision:** a separately reviewed publication extract with an explicit field allowlist, privacy/source-rights checks and appropriate release authorization. Retrieval of the raw file alone does not satisfy those conditions.

## qanon-dossier: synthetic and construct-validity holds remain

| Observed evidence | Exact locator | Review consequence |
|---|---|---|
| README expressly identifies six downstream datasets as synthetic and disclaims their amplification figure as evidence of audience manufacture | `README.md:150` | Retain as synthetic pipeline/fixture material, not empirical cross-platform evidence. |
| Sample generator constructs researcher-authored posts and synthetic author strings | `collect_datasets.py:353`, `:355`, `:359`, `:370`, `:371` | Generator behavior is visible by source inspection; it was not executed. |
| Code warns that real board labels and synthetic platform columns are mixed and that the diaspora replication is invalid on these data | `multi_dataset_analysis.py:185`, `:188`, `:191` | Preserve the rejected cross-platform inference; do not silently merge label families. |
| BITE code declares hand-set weights, no human-coding validation, no inter-rater reliability and no stance/negation handling | `bite_scorer.py:12`, `:15`, `:18`, `:21` | Treat scores as exploratory lexical measures. Do not infer coercion, membership, control or hidden coordination. |

The catalog contains one populated `local_path` for qdrops and six null downstream paths; those metadata were read without printing post content. A populated path is not an authentication or rights-clearance receipt. Repository prose still contains broader interpretations; this review accepts the explicit limitations, not every adjacent substantive statement.

A read-only scan of all tracked paths at this HEAD found no basename beginning `LICENSE`, `LICENCE`, `COPYING` or `NOTICE`. Catalog license labels are repository metadata and have not been independently authenticated as source grants. Preserve rights review before bulk copying corpus contents or treating the whole repository as freely reusable.

## occult-corpus-research: specific historical defects remain visible

| Observed evidence | Exact locator | What is and is not verified |
|---|---|---|
| Three stored smoke reports each record `pass: true` and `posts: 0` | `reports/available/wf-2026-08-15T21-05-58.smoke.json:3`, `:12`; same lines in `21-07-53` and `21-08-04` reports | Existing report bytes inspected; raw ZIPs were not acquired or rerun. |
| Available-analysis report calls them diagnostics; a later successful archive was reported but absent from that report's local inputs | `reports/available_analysis_summary.md:5`, `:11`, `:12`, `:13`, `:21` | This supports a bounded empty-post hold, not a claim that no successful archive exists anywhere. |
| Empty posts append a warning while `pass` starts true; CLI exit follows `pass` | `analysis/smoke_test.py:31`, `:64`, `:65`, `:82` | Warning-only empty handling remains in source. A caller ignoring warnings can misread archive validity as analysis eligibility. No runtime reproduction claimed. |
| Loop variable uses plural `posts`, but missing-thread check tests singular `post` | `analysis/smoke_test.py:42`, `:53` | That branch is unreachable for the enumerated post collection by direct code inspection. No test was run. |
| Initial analysis explicitly marks no-post data as blocked for post topics | `analysis/initial_analysis.py:43` | Preserve this existing safeguard. The defect is not an assertion that every component lacks an eligibility gate. |
| README claims original author identities are never stored; extension parser retains author identifiers and `innerHTML` | `README.md:106`; `extensions/wizardforums-scraper/lib/xf-parse.js:222`, `:223`, `:234` | End-to-end anonymization is not established for this extension path. |
| Parsed post fields enter stored records and export to JSONL; CSV columns also include author fields | `extensions/wizardforums-scraper/content/content.js:140`, `:144`, `:217`, `:218`, `:252`, `:253`, `:269` | The source path preserves these fields. No live crawl, exposure or exploit is alleged or tested. |
| README claims MIT and points to LICENSE; tracked license-name scan finds no matching file | `README.md:130`, `:132`; complete tracked-path scan at pinned HEAD | The referenced license file is missing in this inspected tree. Do not treat that absence as a legal conclusion about all components or upstream rights. |
| Extension documentation discusses session-accessible content and a site's claimed TDM reservation | `extensions/wizardforums-scraper/README.md:63`, `:66`, `:70`, `:72` | This is repository documentation of a rights concern. Current site policy and legal application were not independently checked here. |

**Retain the empirical hold** until a specific authorized nonempty corpus is acquired, its coverage and provenance are documented, and analysis eligibility is separately verified. **Retain privacy and HTML-handling holds** until the actual export path is reviewed and tested with harmless fixtures. Do not equate text cleanup with HTML sanitization, author hashing elsewhere with this extension's behavior, or a warning with a failing gate.

## Next actions and completion limits

1. Root may integrate this review, repo refs and minimal artifact receipt while excluding the private timeline and raw corpora.
2. Record the smoke-validator and extension privacy discrepancies as bounded future fixes, preserving current behavior and exact locators. This review did not authorize or implement those fixes.
3. Keep synthetic and empty examples available only under explicit fixture/diagnostic status. Keep DIALOG and Frankism separate and make no person-level inference from corpus labels, symbols or co-occurrence.

The requested source-inspection pass is complete. No factual graph admission, production change, corpus execution, upstream mutation or new personal-data collection occurred.
