# Olympus research team handbook

Prepared 16 October 2026. Installed skill: lead-evidence-teams-v2. This is a documented operating workflow, not a claim that every case chat has autonomous worker tools or that worldwide research is complete.

# Olympus research operations v2

Version: 2026-10-16. A source-preserving operating redesign and bounded local trial. This handbook supplements frozen protocols; it does not amend their manifests, certify new factual claims, change PR14, or authorize publication.

## Decision

Make each existing case chat the durable home of a case brief, source inventory, independent question queue and checkpoint. Give actual runtime workers exclusive, outcome-based assignments. Country leads decide routine research steps; the main coordinator handles priorities, cross-case disputes, consequential changes and delivery. A saved chat is not proof that a squad is running.

The immediate global queue is India and United States corporate ownership, buyouts, government/military procurement and current oligarch-linked firms. Other-country cases remain in the authorized worldwide queue at lower priority; routine lawful public-source research and relevant cross-border questions can proceed when capacity permits. “Worldwide” is a long-term coverage goal, not a claim of exhaustive reading or a license to expand every branch now.

## 1. Replace the serial approval chain

The present bottlenecks are operational: the root repeatedly reloads whole packets and redoes local review; many agents research overlapping facts; UI acceptance occupies research slots; title-and-role prompts are mistaken for actual execution. Adding more role descriptions does not fix these.

Use four decision levels:

1. Evidence worker owns one question, source family, historical/current boundary and output path. It can select ordinary search queries, inspect lawful public records, retry permitted retrievals, calculate and checkpoint within scope.
2. Case lead owns the next-question queue and chooses the next useful branch. It verifies dependencies, obtains a separate skeptical review for new consequential evidence, and returns a compact delta. It does not wait for root approval to perform routine authorized steps.
3. Country lead reconciles cases, prevents duplicated retrieval, adjudicates non-consequential task overlap and schedules available workers. It keeps a short list of ready, running, review-needed and blocked work.
4. Root reviews exceptions and release gates: cross-case identity conflicts, materially changed meaning, unresolved primary-source contradictions, new sensitive disclosure, external action or publication. A prior approval is reused only for the exact unchanged hash and scope. New consequential claims still receive source review; efficiency is not a reduced evidence standard.

Keep a review receipt alongside the artifact. The root needs the decision, changed claim IDs, source locations, hard caveats, test receipt and exact delta. It should reopen originals for consequential disputes, rather than re-reading every unchanged byte.

## 2. Make capability a first-class field

Official documentation distinguishes Project context, actual tasks and API orchestration. Projects group chats and sources; the Agents API provides configured subagent tools and shared environment behavior; dots can coordinate background agents. These are separate surfaces. The account and current runtime must prove which one is available. [Projects](https://learn.chatgpt.com/docs/projects), [tasks](https://learn.chatgpt.com/docs/dots/tasks-and-memory), [API multi-agent](https://developers.openai.com/api/docs/guides/agents-api/multi-agent).

At activation record: actual runtime; tool names; benign relevant read with timestamp; output location; current concurrency limit; how task completion returns; lifecycle limits; any supported delegation tool and its returned worker ID. Never infer tools from a chat title, a user subscription or an assistant's claim to have spawned agents.

If a case chat lacks delegation: it can perform a bounded source pass with its available tools, then return a native-worker handoff request. The country lead can execute that through real tools. If it lacks source access too: it can formulate the queue, but its factual result remains unverified. Do not claim an API billing entitlement, prompt-cache setting or infinite background loop from Project availability.

## 3. Scope a task so the lead can decide

Each contract specifies one question, case, jurisdiction, time window, as-of date, allowed/prohibited actions, pinned inputs, source families, alternatives, disconfirmation test, exclusive output directory, dependencies, completion test and review policy. A budget checkpoint means “inspect progress and reprioritize,” not “declare success when time expires.”

Use a stable deduplication key for case + factual question/record family + time window + input version. The same question must not be leased to two active workers unless one is an explicitly independent review. Record that review purpose separately so it is not mistaken for wasteful duplication.

The included SQLite queue provides exclusive claim, bounded state transitions, source/output hash checks and a distinct reviewer identifier. It does not spawn agents or enforce a permission boundary. It runs only while an authorized runtime calls it. It deliberately has no automatic lease theft: verify that the old owner stopped before recovery. A scheduler, recurring task and API integration are separate future work, not installed features.

## 4. Protect research capacity

For a seven-slot environment, including root, use the observed live count rather than seven case squads at once. Proposed default allocation: root; India lead; US lead; one rotating source worker; one rotating skeptical reviewer; one UI/release worker; one flexible browser/integration worker. Leads should do useful research themselves while their child runs. End completed children rather than keep idle coordinators.

UI work may borrow a free research slot only when no ready research task is waiting. Reclaim borrowed capacity at the next checkpoint; do not interrupt an active irreversible action. Batch UI acceptance and exact-head review into its own lane. CI waiting should not occupy a reasoning worker that has no useful work, and neither CI success nor UI polish constitutes source acceptance.

This allocation is a proposed local policy, not a universal optimum. [Kim et al., v3](https://arxiv.org/html/2512.08296v3) find architecture benefits depend on task structure; sequential and tool-heavy work can suffer coordination overhead. We therefore parallelize independent source families and keep dependent joins controlled. No published benchmark gain is claimed for Olympus.

## 5. Use compact, reversible context

Maintain three layers:

- Brief: question, outcome, current accepted state, essential caveats and next permitted step.
- Evidence index: immutable artifact paths/hashes, claim/source IDs, document locations, attribution family, dates and prior-review scope.
- Original evidence: accessed only when needed; retained according to permission, privacy and licensing requirements.

A compact handoff is an index plus decision record, never a replacement for evidence. Preserve negation, units, denominators, date basis, unresolved identity, allegations, denials and rejected alternatives. If a claim changes, invalidate its dependent extracts/reviews rather than silently carrying a favorable old status forward.

Before printing a source register, apply an explicit metadata allowlist. The pilot encountered embedded cookie/header metadata in a normal source JSON. The new source-index helper omits those fields; a sanitized projection is not a sanitized original. Preserve originals under existing access controls, and never re-export secrets or incidental personal data.

Use source hashes to detect identical bytes, but keep different source origins and historical versions explicit. Same hash is not proof of truth; different hashes may reflect navigation or formatting, not changed facts. An issuer statement mirrored by an exchange is still one provenance family. A reviewer may read the same source independently without creating a second source.

[Anthropic's context guidance](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) and [Simon Willison's subagent chapter](https://simonwillison.net/guides/agentic-engineering-patterns/subagents/) support focused contexts and selective retrieval. We adapt those ideas to evidence records whose qualifications must survive compression.

Provider prompt caching is separate from source reuse. [OpenAI's documentation](https://developers.openai.com/api/docs/guides/prompt-caching) describes matching rendered prefixes and infrastructure reuse. We configured no provider cache and have no cached-token, cost or hit-rate telemetry. Shorter local handoffs do not establish API savings.

## 6. Make skepticism executable

Before searching, record the strongest ordinary alternative and a decisive observation that would refute or narrow the hypothesis. Ask for a record that could distinguish alternatives, rather than another article repeating the desired connection.

For ownership: legal entity, legal holder, beneficial/economic interest, votes, control, class/denominator and valid date are different fields. For acquisitions: announcement, signed agreement, completion, accounting control, later minority purchase and settlement may differ. For procurement: framework/ceiling, obligation, call-off, invoice, accepted delivery, outlay and recipient receipt are not interchangeable.

For a risk indicator retain definition/version, eligibility rule, universe, numerator, denominator, missing-data state and interpretation. A zero, unknown and ineligible case are distinct. The Open Contracting Partnership's R018 single-bid indicator requires competitive open/selective procurement; do not score a noncompetitive follow-on as R018 merely because it shows one offer. That is a method-selection question, not a corruption conclusion. [OCP guide, physical PDF p.41](https://www.open-contracting.org/wp-content/uploads/2024/12/OCP2024-RedFlagProcurement-1.pdf). This rule was supplied by the parallel journalism-method pass and independently located there; this operations pass did not read the whole guide.

Reviewers inspect actual evidence and return supported, qualified, rejected or needs-source decisions. They must seek counterevidence, not just polish the producer's prose. MAST's system-design, coordination and verification categories help classify operational failures; the paper does not prove a universal failure rate for today's models. [Cemri et al., v3](https://arxiv.org/html/2503.13657v3).

## 7. Browser-mediated chat control

One authorized operator owns browser navigation. Its control loop is: exact saved chat identity → inspect latest visible messages → prepare bounded delta → submit once → verify displayed message → await/read resulting answer → capture source/task references and actual status. Reconcile uncertain sends by reading the chat before retrying. A spinner ending or a title persisting does not prove a task's facts were verified.

Do not paste entire dossiers repeatedly. A chat without local-file access needs a small reviewable capsule and accessible source links, not workspace paths that it cannot open. Preserve existing case chats; avoid duplicating them. The generated per-case prompts are prepared but not posted. Their capability-probe stage precedes any claim that a squad exists.

## 8. Evidence and completion gates

Worker completion requires artifact existence, content readback, pinned inputs still matching, stated coverage, unresolved fields and next action. Local acceptance means the assigned bounded outcome was checked; it is not public release or canonical graph admission. A separate source audit may still be required.

Root receives updates when a meaningful result is ready, a blocker changes the next action, evidence reverses a hypothesis, or approval is needed. Routine activity stays in the case checkpoint. Do not wait for every branch before sending a completed useful part.

Escalate denied access without bypass; uncertain identity without merging; current-fact gaps without present-tense certainty; new sensitive or reputational content before transmission. Keep PR14's existing source and release scope unchanged. Every future publication remains a separate decision.

## 9. Measure the tradeoff honestly

For each task track owner, start/end, artifact/claim IDs, source families, original acquisitions versus verified reuse, duplicate work, review time, input/output bytes, returned caveats, observed failures and unavailable metrics. Count real worker actions, not role labels. Compare like-for-like tasks only with a deliberately matched baseline, repeated runs and an independent correctness rubric.

The included trial is a single real reuse/checkpoint exercise on two existing packets. It can demonstrate queue behavior and expose handoff failures. It cannot establish causal speedup, lower model cost, better investigative accuracy or broad safety. Report the privacy-handling mistake and documentation mismatch, not only passing tests.

## 10. Adoption sequence

1. Country leads use contracts and exclusive outputs immediately for their authorized work.
2. Apply the metadata-safe source view before reading registers; retain exact hashes and original locators.
3. Use the trial's proposed next-record tasks only after deduplicating against each lead's current queue.
4. Root/browser operator may later post the prepared prompts after verifying each target and capability. This packet does not claim that happened.
5. Revisit framework installation only if the lightweight queue fails a demonstrated need. Tool shortlist decisions and prerequisites are in TOOL-SHORTLIST.md.


# Tools, plugins and repository decisions

Checked 16 October 2026. Prefer the tools already working. A framework is not a control channel for existing ChatGPT Project chats, and an open-source license does not supply model credits, persistent infrastructure or authority to share data.

## Use now: current runtime + local queue

Native worker creation/return, web search and local Python reads have actually succeeded in this trial. Python's SQLite module is present. The new local queue and source-index helper require no network service, API credential or paid model integration. They provide exclusive work ownership, input/output pins and sanitized metadata views. Measure duplicate claims, checkpoint gaps and review latency. They do not start jobs, provide durable hosting, authenticate actor identities or enforce access permissions; those remain runtime and operator responsibilities.

## Use existing GitHub connector, within scope

Plugin discovery returned GitHub as installed/enabled. A benign authenticated-user read succeeded. This verifies that read connection, not unrestricted repository access or a write grant. Keep CI/PR inspection in its own lane; do not use a repository workflow as a reason to block independent source research. No app, repository or GitHub changes were made by this methods task. Search for GitHub/Exa/Zotero returned only the eligible GitHub item in this pass; no blanket absence claim about other integrations follows. Exa tools are exposed but were not connection-tested here because native web search met the need.

## Defer: OpenAI Agents SDK

[Repository](https://github.com/openai/openai-agents-python), [release history](https://github.com/openai/openai-agents-python/releases). The repository reports MIT licensing and Python 3.10+; v0.24.0 dated 15 October 2026 was visible. It offers tools, handoffs, sessions and tracing. For a custom API-backed deployment it could make orchestration observable, but it requires a configured model provider and an execution/service lifecycle. Its documented OpenAI examples use API credentials. Existing ChatGPT subscriptions and case chats do not automatically provide that deployment. Do not install or run it for this task; no new credential or spending authority is assumed. Reconsider only if a measured queue limitation warrants a separately approved implementation. Proposed success measure: recover interrupted work without duplicate side effects and expose per-run cost/latency that current tools cannot report.

## Defer: LangGraph

[Repository](https://github.com/langchain-ai/langgraph), [release history](https://github.com/langchain-ai/langgraph/releases), [persistence documentation](https://docs.langchain.com/oss/python/langgraph/persistence). The repository displays an MIT license; the observed release list includes langgraph 1.2.15 and component releases on 12–15 October. Checkpoints and stores have different scopes. This is useful if a custom service genuinely needs resumable graph execution, but it adds model integration, a chosen durable backend, migrations and operations. The in-memory example is not proof of survival after process loss. No deployment is installed. Measure restart recovery, version-safe replay and duplicate execution under fault injection before adoption. Package versions and backend terms must be pinned at implementation time.

## Reference only: MAST

[Author repository](https://github.com/multi-agent-systems-failure-taxonomy/MAST), [paper v3](https://arxiv.org/html/2503.13657v3). Useful as a failure-label vocabulary and a source of evaluation ideas. The inspected repository lists 37 commits, but the retrieved view did not establish the latest commit date or a repository license; a direct LICENSE request failed. Do not call it permissively licensed or production-maintained without further verification. The paper's displayed license is CC BY-NC-ND 4.0; code/data terms may differ. No code or dataset is installed or copied. A hosted LLM judge would introduce provider/data/cost considerations and is not required to apply the taxonomy manually.

## Do not add a memory/plugin stack merely to create activity

A new vector database, paid research service, browser-control library or multi-agent wrapper must solve a measured gap. File hashes plus an explicit source index already support this bounded corpus. Durable source retrieval, safe UI control and completion acknowledgement are different requirements; an all-in-one marketing claim is not evidence that they work here. No plugin permission was expanded and no new plugin was suggested for installation in this pass.


# Reference and reading coverage

This selected pass covers 24 records: 16 agent/practitioner/tool/Reddit sources and 8 journalism/ownership/procurement sources. Reading depth is stated below. Abstracts and anecdotes are not full-paper verification or performance evidence. No complete copyrighted books are reproduced.

## JM01: Story-Based Inquiry: A Manual for Investigative Journalists

Mark Lee Hunter and contributors; UNESCO — 2011 edition; publisher page updated 2023-08-25

Source: https://www.unesco.org/en/articles/story-based-inquiry

Read: Selected sections, not full-book reading. Location: Chapter 2 hypothesis formulation and revision; Chapter 7 fact-checking, alternatives, source attribution and reply procedures; chapter headings and extracted PDF positions checked.

Limits: Practitioner handbook, not an empirical guarantee of discovery. Contacting subjects remains a separate authorized action. Absence of response is not guilt.

## JM02: Red Flags in Public Procurement: A guide to using data to detect and mitigate risks

Open Contracting Partnership — 2024

Source: https://www.open-contracting.org/resources/red-flags-in-public-procurement-a-guide-to-using-data-to-detect-and-mitigate-risks/

Read: Selected introduction, data/implementation guidance and R018/R019 indicator sections; not all 100 PDF pages. Location: What are red flags?; data requirements; R018 Single bid received, physical PDF page 41, zero-based page 40; R019 following page.

Limits: Local procedure codes, exemptions, market context, missing data and versioning require validation. One offer in a noncompetitive follow-on cannot simply be scored as R018.

## JM03: Citizen Investigations: Finding Out Who Owns Corporations

Global Investigative Journalism Network — 2019-09-20

Source: https://gijn.org/resource/citizen-investigations-finding-out-who-owns-corporations/

Read: Selected chapter sections: registries, SEC filings, company and court records, limitations of corporate-registration information. Location: Researching Corporations and Their Owners; Official Government Registries; United States; Other Sources.

Limits: A 2019 guide's service sizes, links and access terms are not current facts; verify each chosen service now. Do not import private addresses into the public graph.

## JM04: Beneficial Ownership Data Standard schema reference

Open Ownership / Beneficial Ownership Data Standard contributors — Documentation labelled 0.4; accessed 2026-10-16

Source: https://standard.openownership.org/en/latest/standard/reference.html

Read: Selected schema sections: statements, record identifiers, publication details, provenance, direct/indirect interests and unspecified records. Location: Statement; Source; Record Details (entity); Direct Or Indirect; Unspecified Reason.

Limits: A schema-valid statement is not a verified legal identity. The latest URL can change; pin a released schema or repository revision before implementing an adapter.

## JM05: This could save us months of work — Use Cases of AI and Automation Support in Investigative Journalism

Besjon Cifliku and Hendrik Heuer — 2025-03-20, arXiv v1; CHI EA 2025 related DOI

Source: https://arxiv.org/abs/2503.16011

Read: Selected full-text sections 3 Method, 4 taxonomy, 5 Discussion/Limitations and conclusion. Location: Sections 3.1–3.3, 4, 5.1–5.3.

Limits: Eight Germany-based participants discussed an elicitation video; they did not interact with the prototype. This is not a measured Olympus productivity benchmark.

## JM06: Empowering Investigative Journalism with Graph-based Heterogeneous Data Management

Angelos-Christos Anadiotis and coauthors — 2021-02-08, arXiv v1

Source: https://arxiv.org/abs/2102.04141

Read: Abstract and selected introduction/use-case requirements; not full experimental replication. Location: Section 1 requirements R1/R2/R3/R4 and constraints C1/C2/C4; Section 2 use case.

Limits: Reported speedups are for the authors' system and datasets. Connectivity is not evidence of influence or causation, and shared nationality is not a meaningful ownership edge.

## JM07: Exploring the In-Context Learning Capabilities of LLMs for Money Laundering Detection in Financial Graphs

Erfan Pirmorad — 2025-10-29, arXiv v2; ICDMW 2025 reference shown

Source: https://arxiv.org/abs/2507.14785v2

Read: Abstract and version/venue metadata only. Location: Abstract and submission history.

Limits: The abstract describes synthetic AML scenarios and an exploratory study. It cannot establish real-person suspiciousness, calibrated guilt probabilities or transferability to procurement journalism.

## JM08: RISKTAGGER: Evidence-Guided LLM Agent for Post-Incident Forensic Analysis of Money Laundering in Web3

Dan Lin and coauthors — 2026-07-11, arXiv v2

Source: https://arxiv.org/abs/2510.17848v2

Read: Abstract and version metadata only. Location: Abstract; submission history.

Limits: Author-reported results concern five Web3 incidents; not independently replicated here and not evidence of general performance on company ownership or government spending. No published venue was verified in this reading.

## OM01: Multi-agent

OpenAI — Current documentation, accessed 2026-10-16

Source: https://developers.openai.com/api/docs/guides/agents-api/multi-agent

Read: selected_sections. Location: When to use subagents; enable orchestration; environment and tools; observe delegation.

Limits: API configuration does not establish capabilities in an ordinary Project chat.

## OM02: Projects and chats

OpenAI — Current documentation, accessed 2026-10-16

Source: https://learn.chatgpt.com/docs/projects

Read: selected_sections. Location: Choose a project; Work in a project; Start a chat without a project.

Limits: A project does not itself confer direct local-filesystem access or prove a running worker.

## OM03: Tasks and memory

OpenAI — Current documentation, accessed 2026-10-16

Source: https://learn.chatgpt.com/docs/dots/tasks-and-memory

Read: selected_sections. Location: Assigned work, task environments and continuation.

Limits: Account/runtime availability and lifecycle must be observed; no infinite-autonomy claim.

## OM04: Prompt caching

OpenAI — Current documentation, accessed 2026-10-16

Source: https://developers.openai.com/api/docs/guides/prompt-caching

Read: selected_sections. Location: Why caching matters; rendered prefix matching; settings; FAQ.

Limits: No API cache configured or savings measured; changing prefixes/settings can affect reuse.

## OM05: Rethinking skills and prompts for GPT-6 Astra

Eric Provencher / OpenAI — 2026-09-11

Source: https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra

Read: selected_sections. Location: Better skills; clear trigger descriptions; avoid context bloat.

Limits: Practitioner guidance, not a benchmark of this workflow; no model migration performed.

## OM06: How we built our multi-agent research system

Anthropic engineering team — 2025-06-13

Source: https://www.anthropic.com/engineering/multi-agent-research-system

Read: selected_sections. Location: Benefits, architecture, task prompting and evaluation.

Limits: Vendor internal evaluation; gains and token ratios are not Olympus measurements or universal effects.

## OM07: Effective context engineering for AI agents

Prithvi Rajasekaran, Ethan Dixon, Carly Ryan, Jeremy Hadfield / Anthropic — 2025-09-29

Source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

Read: selected_sections. Location: Context retrieval; compaction; structured notes; subagent architectures.

Limits: Compression can omit crucial context; artifact reference is not factual corroboration.

## OM08: Why Do Multi-Agent LLM Systems Fail?

Mert Cemri and coauthors — arXiv v3, 2025-10-26

Source: https://arxiv.org/html/2503.13657v3

Read: selected_sections. Location: Abstract; introduction; dataset/annotation discussion; taxonomy passages.

Limits: 150 traces informed taxonomy, larger dataset used model-assisted annotation. Reddit claim that all 1600+ were hand-annotated is inaccurate. No replication here.

## OM09: Towards a Science of Scaling Agent Systems

Yubin Kim and coauthors — arXiv v3, 2026-04-08

Source: https://arxiv.org/html/2512.08296v3

Read: selected_sections. Location: Abstract and selected setup/results passages.

Limits: The revised abstract describes 260 configurations/six benchmarks, unlike older 180/four summaries. No universal superiority or Olympus speedup inferred.

## OM10: Subagents, Agentic Engineering Patterns

Simon Willison — 2026-03-17 chapter; accessed 2026-10-16

Source: https://simonwillison.net/guides/agentic-engineering-patterns/subagents/

Read: selected_sections. Location: Explore subagent; parallel and specialist subagents.

Limits: Practitioner chapter, not controlled performance evidence; runtime support differs.

## OM11: In practice, our multi-agent failures were almost never the model: they were the handoffs

u/Inevitable_Fee1895 and commenters — Displayed relative date about three months; exact date not independently established

Source: https://www.reddit.com/r/AI_Agents/comments/1ulcleg/in_practice_our_multiagent_failures_were_almost/

Read: anecdote. Location: Post and selected comments on unrecorded completion and acknowledgement.

Limits: Self-reported experience, promotional/selection risk; MAST hand-annotation assertion corrected against OM08; unrelated judge error rates not adopted.

## OM12: The real reason your multi-agent system fails is what gets lost between agents

Reddit post author/commenters — Search metadata 2026-02-18; page accessed 2026-10-16

Source: https://www.reddit.com/r/AI_Agents/comments/1r86fmq/the_real_reason_your_multiagent_system_fails_isnt/

Read: anecdote. Location: Post and selected comments on missing alternatives and shared context.

Limits: Not independent technical validation; product suggestions and broad claims not adopted.

## OM13: Your coding agent prompt often contains old versions of files it edited

u/jabulari — Search/page relative dates conflict; exact publication time not relied upon

Source: https://www.reddit.com/r/ChatGPTCoding/comments/1wsrtii/your_coding_agents_prompt_often_contains_old/

Read: anecdote. Location: Post and author limitations about replay/live tests.

Limits: Reported dataset statistics not replicated; author reports no live improvement or lower cost in small tests. No benchmark number adopted.

## OM14: openai-agents-python README and releases

OpenAI — v0.24.0, 2026-10-15 visible

Source: https://github.com/openai/openai-agents-python

Read: selected_sections. Location: MIT label; Python prerequisite; model credential example; sessions/tools; latest release.

Limits: Not installed; source availability and license do not grant paid API usage.

## OM15: LangGraph README, release list and persistence docs

LangChain — Current pages accessed 2026-10-16

Source: https://docs.langchain.com/oss/python/langgraph/persistence

Read: selected_sections. Location: Checkpointers versus stores; README MIT label; release list.

Limits: No backend deployed; in-memory examples do not prove crash durability; package and backend terms require implementation review.

## OM16: MAST repository

MAST authors — Current page accessed 2026-10-16

Source: https://github.com/multi-agent-systems-failure-taxonomy/MAST

Read: selected_sections. Location: README; file tree; commit count; attempted LICENSE retrieval.

Limits: Repository license and latest commit date not verified; direct LICENSE request failed; no install or data import.

