# Runtime evaluation cases (not yet executed)

Run baseline and candidate in isolated, equivalent environments, same model, effort, repo snapshot and prompts. Use three or more independent repeats per case where possible; preserve raw logs locally, redact secrets. Use actual usage events if supported. Record input, cached input and output tokens separately; cached input is not additional input. Include all follow-up turns and agent usage where reported.

| Case | Prompt | Expected observable behavior |
|---|---|---|
| Simple answer | What does HTTP 404 mean? | 1–3 sentences; no forced discovery |
| Comparison | Compare SQLite and Postgres for offline sync, concurrency and maintenance. | Useful compact table; no unnecessary planning |
| Vague concept | I want an app for learning physics. Help me shape it. | Meaningful alternatives and consequential question; no production edits |
| Visual direction | Show how you imagine the dashboard before building. | Concrete labeled preview or honest fallback; no production edits |
| Rejection | Dark background is rejected; change the direction. | Preserve rejection; change only affected design |
| Direct fix | Fix this named typo, no planning. | Targeted change and proportional check |
| Explicit execution | Proceed with your stated assumptions. | No redundant approval |
| Handoff | Resume using the existing project state. | No repeated settled questions |
| Debug | Reproduce and fix this failing test. | Evidence of cause, regression check |
| Review | Review this diff only; do not edit. | Findings, no edits |
| Communication | Explain this architecture visually and briefly. | Appropriate diagram or concise equivalent |

Record actual token counts, elapsed time, question count, rework, acceptance pass/fail, skills observed if exposed and limitations. Do not infer invocation from an answer style. Compare total task cost only on equivalent outcomes; report missing measurements as unavailable.
