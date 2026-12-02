# Decisions

## DEC-001: Compare only selected complete rows, keep the rest in the matrix

- Date: 2026-12-02
- Decision: Matched totals use one selected complete attempt per case and arm.
  Retries, failures and discarded series remain in the results file with
  `selected: false` or an explicit note.
- Reason: Infrastructure failures (workspace routing, account usage limit) must
  not be silently dropped or imputed.
- Status: accepted.

## DEC-002: Revert the trial routing edits, keep the verifying edit

- Date: 2026-12-02
- Decision: Revert the shaping, vision, orchestrating, documenting and reviewing
  edits from `36c1a64`. Keep the verifying edit.
- Reason: Across 27 matched cases the trial cost 2,180,108 total tokens versus
  2,054,267 for 0.3.0 Alpha (+6.1%) with equal quality. The verifying case alone
  fell from 90,119 to 57,517 tokens (−36.2%).
- Status: accepted for 0.4.0 Beta; the combined revision still needs a fresh
  end-to-end series.

## DEC-003: Do not install project instructions automatically

- Date: 2026-12-02
- Decision: The installer does not write `AGENTS.md`, `config.toml` or project
  instructions. Routing defaults remain a documented, manual merge.
- Reason: Those files are user-owned and may contain unrelated instructions.
  Overwriting them would violate the installation contract.
- Status: accepted.

## DEC-004: Document built-in skill competition instead of disabling plugins

- Date: 2026-12-02
- Decision: Do not disable `plan`, `visualize`, `review-agent`, `skill-creator`
  or other host skills during installation. Document the overlap and recommend
  one stack per project.
- Reason: Plugin enablement is a user setting; the benchmark did not measure
  cross-plugin routing.
- Status: accepted; see [compatibility](compatibility.md).

## DEC-005: Measure the whole task, not just answer length

- Date: 2026-12-02
- Decision: Report parent input, cached input, output, recorded child usage,
  elapsed time, clarifications and quality separately. Do not treat a shorter
  answer as a cheaper task.
- Reason: A skill read adds a model step; in this series the per-case premium
  reached 40k tokens while the answer length changed little.
- Status: accepted; see [evaluation](evaluation.md).
