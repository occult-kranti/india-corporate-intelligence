# Round and role contract

Use one integration owner and exclusive paths. Treat task names as roles, never professional credentials or permanently deployed staff.

Required task fields: `task_id`, `case_key`, `question`, `jurisdiction`, `time_window`, `as_of`, `baseline_refs`, `input_sha256`, `source_families`, `owner`, `worker_id`, `exclusive_output`, `dependencies`, `permitted_actions`, `excluded_actions`, `ordinary_alternative`, `disconfirming_test`, `completion_criterion`, `reviewer`, `status`, `next_action`.

| Role | Own output | Gate |
|---|---|---|
| Advisor | methods brief and rubric | Defined question, source baseline and measurable outcome |
| Source researcher | one source-family/case packet | Exact source locators and access/coverage record |
| Skeptical reviewer | separate decision and rejected joins | Read relevant originals; state qualification and disconfirmation |
| Code/validation worker | scripts, fixtures and receipts | Executed checks with bounded interpretation |
| Coordinator | canonical index, accepted delta and release receipt | Reconciled ownership, holds and remote destination |

Record each round with `round_id`, `recorded_at`, `skill_before`, `skill_after`, `goals`, `input_refs`, `output_refs`, `checks`, `review_decisions`, `failures`, `unavailable_metrics`, `next_three`. Do not reconstruct timestamps from memory; distinguish event time from checkpoint recording time.

Use an exclusive task lease or equivalent owner record. A local queue records work; it does not authenticate workers, schedule them or enforce a permission boundary. Reuse reviewed unchanged dependencies only at their exact hash and scope. A source change invalidates dependent reviews until assessed.

For a skill exercise preserve request, supplied artifacts, candidate output, rubric, score and reviewer receipt. Report a count only against a stated fixture denominator. Never silently replace a failed output with a corrected one.
