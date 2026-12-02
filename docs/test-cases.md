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
