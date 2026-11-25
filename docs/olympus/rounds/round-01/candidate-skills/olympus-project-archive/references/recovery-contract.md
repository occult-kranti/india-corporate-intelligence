# Recovery contract

For each artifact retain: stable ID; title; original filename; source/source-family; documented date and date type; recovery time; representation; original SHA-256 and byte size when acquired; exported path/hash/size; original private locator held separately; existing repository match; evidence/review status; privacy/rights/synthetic/empty-data holds; next action.

Keep public manifests to an explicit allowlist. Source registers can contain cookies, response headers, raw HTML or personal identifiers. Read only required metadata before deciding whether original bytes may be exported. Do not treat a public repository's existence as a new license or as evidence quality.

Coverage states:

- Exact bytes: acquired file verified by hash; may still be a summary of an unrecovered chat.
- Redacted export: a derived copy with enumerated removals and separate hashes.
- Partial export: only part of the requested item is present.
- Checkpoint summary: a dated report; test/release claims remain historical unless independently checked.
- Memory lead: retrieval context needing an accessible artifact.
- Unavailable: exact blocker and bounded search coverage recorded.
- Held metadata only: artifact exists but original bytes are excluded from this public destination.

Precedence: preserve kickoff index as history; use Source 04 over earlier deployment statements, later dated checkpoint receipts over Source 04 where they explicitly supersede it, and freshly inspected remote receipts for current repository/deployment status. A later operating reference alone is not a deployment receipt.

An archive manifest can leave structured `claims` empty when it does not reconstruct empirical claims. State that honestly. Existing research assertions stay in their source artifacts with original qualifiers; no graph import is implied. Preserve a separate gap for every known missing full transcript or raw evidence packet.

A release receipt records repository, visibility, branch, parent SHA, commit SHA, tree SHA, paths, remote-read timestamp, observed CI/deployment state and checks. Avoid self-referential hashes: the manifest need not hash itself; pin it through the Git commit or a detached receipt. If a follow-up receipt commit is used, explain its scope.
