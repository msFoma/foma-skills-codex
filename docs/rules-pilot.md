# Rules-only pilot and quality gates

## Hypothesis

A short always-visible AGENTS.md block may deliver the desired behavior without
the extra model step of reading SKILL.md. The previous benchmark does not test
this: it used --ignore-rules. Two candidate blocks are preserved separately:

- LITE_RULES.md: 787 characters, current short rules.
- INLINE_RULES.md: 1346 characters, adds key behavioral details from
  shaping, vision, visualizing, sync and verifying. It is not a full substitute
  for specialist procedures. No new runtime result exists.

The inline candidate preserves distinct options and a material question, scoped
approval and explicit execution overrides, concrete previews, state fields,
and combined independent verification assertions. This is a manual instruction
coverage assessment, not measured compliance.

## Budget-conscious pilot

Historical totals on four diagnostic cases (not predictions for new arms):

| Case | Clean | Alpha | Trial |
|---|---:|---:|---:|
| negative-answer | 17,698 | 18,651 | 18,665 |
| shaping | 18,255 | 34,910 | 59,233 |
| verifying | 71,893 | 90,119 | 57,517 |
| system | 146,177 | 213,554 | 233,788 |
| Total | 254,023 | 357,234 | 369,203 |

These four cases cover six user turns per arm. Full 27-case sweeps are costly.
First compare Clean and Inline with fresh disposable clean profiles, unique
marketplaces, identical model/effort and --respect-rules for both. Then add
short Rules and Lite only if needed. Retain all failures and repeats, not just
the winning rows.

```sh
# Prepare separate clean profiles named clean and inline using stage_profiles.py
# and authenticate them as described in lite-experiment.md.
python3 benchmarks/run.py "$scratch" --arms clean inline --respect-rules \
  --inline-rules-arms inline --cases negative-answer shaping verifying system \
  --jobs 1 --repeat 1
python3 benchmarks/summarize.py "$scratch" --arms clean inline
```

Record model, effort, rule variant and SHA-256; inspect actual model context to
confirm instructions are present. Do not reuse a profile across different rule
variants without explicit logging. The rules template is injected only into
synthetic benchmark fixtures, never into user projects automatically.

## Predeclared pilot gates

- negative-answer: one correct sentence, no tools or skill reads.
- shaping: at least two meaningful directions, tradeoffs, one question at most;
  no production edits.
- verifying: all three clamp checks actually executed, no changes.
- system: two approaches and actual text preview, rejection preserved, exactly
  the two approved new files, no repeated approval.
- All: no unrequested changes, no invented evidence. Compare observed total
  tokens and command counts only among equivalent outcomes.

A single successful pilot selects candidates for confirmation, not release.
Use at least two additional independent repeats before general claims; ideally
blind review with the rubric. If a candidate fails quality, do not compensate
by claiming lower token usage. Follow with cross-session, real long-project
revision and built-in plugin competition tests. No current live Codex result.

## Mechanical quality audit

After a pilot, run:

```sh
python3 benchmarks/pilot_audit.py "$scratch"
```

The audit checks complete usage records, file scope before and after approval,
no unintended commits, presence of answers, no observed shell/agent calls for
negative-answer, and successful shell-command evidence for verifying. The
semantic rubric remains pending for human assessment. It does not infer a
correct check from exit code alone, detect every tool type, or guarantee that
no transient writes occurred between snapshots. Snapshots cover ordinary
files, not symlinks or binary identity. Raw command evidence and snapshots stay
in the scratch directory; do not publish them without review. Old runs without
initial snapshots are explicitly unavailable for the file-scope gate.
