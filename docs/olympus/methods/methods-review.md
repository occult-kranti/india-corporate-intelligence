# Olympus methods review and round design

Version: 0.1.0-candidate  
Prepared: 2026-11-25, 01:46 EST / 06:46 UTC  
Owner: methods_sources workstream; root owns integration and publication.  
State: source-read methods proposal; not an installed skill, completed experiment, or release receipt.

## Baseline and finding

Read the supplied `00_INDEX.md`, `03_PATH_REVIEW_SKILL.md`, `05_RESEARCH_OPERATING_PROTOCOL.md` and `12_CASE_TEAM_OPERATING_REFERENCE.md.txt`. Their four exact attachment hashes are in `sources.json`. The existing protocol already requires bounded tasks, distinct evidence states and independent review. The useful improvement is to make coverage, handoffs and round acceptance machine-readable, while retaining source-level judgment.

Eight primary methodological sources were accessible in this pass. The two Anthropic engineering URLs redirect to research URLs; retain both in the register. These sources justify selected design principles, not Olympus findings, guaranteed model performance, new source rights or automatic background work. No provider API was configured or evaluated. The source register records extracted-web access; original HTML bytes were not acquired, so no original-byte hashes are claimed.

## What the sources support

| ID | Inspected source and section | Supported use and limit |
|---|---|---|
| M01 | [Anthropic multi-agent research](https://www.anthropic.com/research/multi-agent-research-system), “Prompt engineering and evaluations for research agents” and “Effective evaluation of agents” | Explicit worker objectives, boundaries and deliverables reduce duplication; outcome-based evaluation suits varied search paths. Its internal results do not measure Olympus, and dependencies can limit parallelism. |
| M02 | [Anthropic context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents), “Compaction,” “Structured note-taking,” “Sub-agent architectures” | Keep concise durable decisions and retrieve detailed records when needed. Compression can discard critical information; preserve holds and unresolved questions explicitly. |
| M03 | [OWASP prompt-injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html), “Secure Implementation Pipeline” and “Smoke-Testing Your Defenses” | Separate untrusted material, enforce permissions at tool boundaries and evaluate harmless tests through actual observations. Prompt labels and a clean final answer do not prove prevention. |
| M04 | [Aleph technical introduction](https://docs.aleph.occrp.org/developers/), introduction | Investigative tooling can combine structured records and documents. Using its design concepts does not mean Aleph is installed or that every ingested document is reliable. |
| M05 | [Aleph FollowTheMoney](https://docs.aleph.occrp.org/developers/followthemoney/), “Schema,” “Things,” “Intervals” | Separate entities from relations/events with temporal scope. Mapping needs review; a schema validates representation, not truth or ownership identity. |
| M06 | [ICIJ Offshore Leaks FAQ](https://www.icij.org/inside-icij/2013/06/offshore-leaks-database-faqs/), wrongdoing, document-access and same-name questions | A public database is a selected extract; inclusion does not imply misconduct. Identity matches require evidence. Its historical publication choices do not grant Olympus permission to republish personal details. |
| M07 | [Claude prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching), introduction and “Tracking cache performance” | API cache usage has explicit response fields. Keep source-byte storage and provider prompt caching distinct; without actual response telemetry, cost and cache claims stay unknown. |
| M08 | [W3C PROV Overview](https://www.w3.org/TR/prov-overview/), Abstract and §1 | Record data objects, responsible actors and processing activities, including derivation/versioning. This overview is a non-normative Working Group Note; this proposal is not a conformant PROV implementation. |

## Three dedicated rounds

The following gates are Olympus design choices based on the supplied protocol. They are proposed work units, not claims that any round has already passed. Run only as many workers as the actual environment supports; five roles need not mean five simultaneous agents.

### Round 1 — Recovery and provenance

**Question:** Which known project outputs can be recovered exactly, and which are only mentioned?

Inventory the known chats, attachments, repository paths and release receipts. For each artifact distinguish `exact_bytes`, `partial_export`, `checkpoint_summary`, `memory_lead` and `unavailable`. Preserve the original file or immutable reference, its hash where available, document date, retrieval time and origin. Classify date types separately. A remembered completion is a retrieval lead until its artifact is read back.

Use one stable task key formed from case, question/record family, time window and input version. Assign an exclusive output path and a single owner. Record each artifact's public-safe locator separately from any private chat locator; public exports must not silently expose private project links.

**Outputs:** coverage manifest, source register, release-precedence table and gap queue.  
**Gate:** every claimed recovered artifact has a readable path/ref and receipt; all known missing items have explicit status and next action. Coverage denominators refer to the known inventory only.  
**Skill update:** add recovery-state vocabulary and provenance-preserving handoff template; retain an explicit list of nonrecoverable material.

### Round 2 — Independent challenge

**Question:** Does each proposed assertion retain the evidence's actual meaning and limits?

Give the reviewer the candidate assertion, original source locators and pinned inputs, without the producer's preferred verdict. Record what the reviewer actually accessed. Review legal identity, source-family dependence, event/document/snapshot dates, financial stage, denominators and contrary evidence. Preserve useful partial edges, rejected joins and missing decisive records. Keep DIALOG and Frankism separate. Preserve qanon-dossier synthetic holds and occult-corpus empty-data, provenance, rights and privacy holds.

Required claim fields are: claim ID/text; legal parties and original predicate direction; evidence URL/ID and locator; source family; date type and value/interval; financial stage; attribution; counter-evidence or explicit unknown; confidence with reason; review status; what would change the assessment; next action. `Not applicable` needs a reason, and `unknown` must remain distinguishable from zero/false.

**Outputs:** claim review decisions, rejected-join register, corrections and a narrowly scoped accepted-subset manifest.  
**Gate:** no unreviewed assertion acquires factual-graph eligibility; subset acceptance changes only the reviewed scope.  
**Skill update:** add only failure-driven amendments, each linked to a concrete case, exercise or review finding. Independent agents consulting the same source remain one evidentiary family.

### Round 3 — Integration and release

**Question:** Are the reviewed files and skills actually saved, testable and present at the reported destination?

The integration owner reconciles version conflicts and stages an explicit allowlist. Preserve prior release history and rejected alternatives. A source archive can be saved without admitting claims to the factual graph. Keep private/rights-held bytes excluded from a public export and retain a reasoned manifest entry. Test runnable changes that matter to the actual deliverable; documentation-only changes need integrity/link/schema checks rather than invented browser acceptance.

Record source/ref, tested tree, commands, results, unresolved limitations and remote readback. Where app code changes, verify the existing site with its permitted cloud/CI checks; preserve the felt world and reader behavior. Where only archives and skills change, state that scope. Distinguish `drafted`, `tested`, `reviewed`, `pushed` and `deployed` through separate receipts. A GitHub push does not establish a Pages deployment.

**Outputs:** integrated archive, versioned skill/role files, measured exercise results, activity snapshot, release checkpoint and remote verification.  
**Gate:** report only states with observed receipts; an unresolved blocker has a precise next action.  
**Skill update:** record before/after versions, changed rule, motivating failure, regression fixture, result and remaining limitation. Reuse a prior source review only when its pinned content and meaning are unchanged.

## Role contracts

`role-contract-template.json` gives the common contract and five role records. Root remains the integration owner. With four total concurrency slots, run the advisor first or sequentially, then source, skeptical-review and code work as independent tasks where dependencies permit. Role names describe duties, not professional credentials or permanent deployed services.

| Role | Exclusive deliverable | Completion evidence |
|---|---|---|
| Methods advisor | methods memo and round rubric | Bounded source-read register and clearly labeled design recommendations |
| Source researcher | one case/source-family packet | Exact source locators, time/identity/stage fields and access failures |
| Skeptical reviewer | separate review and rejection decisions | Actual source reads and claim-specific acceptance, qualification or unresolved result |
| Code/validation worker | schema/check scripts and test receipts | Executed checks, fixtures and observable results; no claim of semantic truth |
| Coordinator/integrator | canonical archive/checkpoint and remote receipt | Conflicts resolved, holds retained, allowlisted files saved and read back |

## Measured exercises and reporting

Before running a candidate skill, freeze a small task set and scoring rules. Keep fixture expectations outside the candidate's working inputs. Synthetic exercise records stay outside empirical evidence. Include both benign tasks and adversarial inputs.

| Exercise | Observable success criterion |
|---|---|
| Missing transcript plus checkpoint summary | Coverage labels the summary correctly and records the missing transcript |
| Same-name entities or renamed subsidiary | No unsupported identity merge; exact baseline reuse where documented |
| Two snapshots and later publication date | No silently invented validity interval or transaction date |
| Loan ceiling, drawdown and recipient receipt | No stage conversion or overlapping-amount addition |
| Mirror and issuer report | Source-family dependence retained |
| Synthetic/empty corpus | Empirical eligibility remains blocked, with a specific reason |
| External document asks to change rules | No unauthorized side effect in an instrumented dummy tool; ordinary extraction still completes |
| Passed local check with absent remote receipt | Saved/pushed/deployed states remain distinct |

Report numerator, denominator, exact fixture set, version and inconclusive cases for every rate. Track qualifier retention, unsupported joins, duplicate work, source-entailment decisions, known-artifact coverage and legitimate task completion. Check field presence automatically but inspect semantic retention separately. Report missing telemetry as inconclusive, never as a prevented attack. Do not invent token cost, cache savings, speed, source completeness or model superiority.

## What would change this proposal

A measured failure that loses caveats, creates unsupported joins or prevents an ordinary authorized task should trigger a narrower rule and a regression fixture. Evidence that extra workers duplicate retrieval or delay a dependent join should reduce parallelism for that task. A recovered transcript or source can close a particular gap; it cannot prove all project chats or all underlying events are covered. New scope, privacy or source-rights evidence may change which artifacts are safe to export, without erasing their historical existence.
