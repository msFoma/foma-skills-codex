# Runtime case coverage

The executable prompts, starting files and acceptance rubrics are in
`benchmarks/cases.py`. The benchmark uses three groups:

| Group | Coverage |
|---|---|
| Individual skills | One positive prompt per canonical skill; the request describes the job without naming the skill |
| Negative controls | One-sentence answer, compact comparison table, one-line code answer, and targeted typo fix |
| System | Explore alternatives, preview before edits, handle a rejected design, implement only after approval, and preserve decisions |
| New conversations | Resume from a fixed state fixture and from a file actually produced in a separate conversation |

Positive routing is scored from observed reads of the packaged instructions.
An acceptable output may still be a routing miss. A harmless extra read and an
unnecessary change to a project file are separate findings. Check the terminal
result plus file snapshots, test execution and persisted decisions where
applicable.

See [evaluation](evaluation.md) for reproduction and measurement rules.

## Result on 2026-12-02

| Group | Observed |
|---|---|
| 21 positive prompts | 21/21 canonical skills were read at least once across the selected arms; 27 cases matched all three arms |
| Negative controls | 4/4 answered without a skill read and matched the requested format |
| System | Pass in all three arms: alternatives, preview, scoped revision, approved implementation, durable state |
| New conversations | Cross-session and resume-state passed in all three arms |
| Unavailable | `sync/optimized` stopped at the account usage limit; corrective rework has no feedback channel |

Quality was manual and unblinded. The clean shaping answer failed because it
developed one direction instead of alternatives. Every other selected answer met
its rubric. Token and time totals are in
[2026-12-02.md](../benchmarks/results/2026-12-02.md).
