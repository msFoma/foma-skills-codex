# Routing and context budget

Select the primary skill by current intent, not the entire project lifecycle. Load another only if the task reaches that stage. Never load all skill bodies at startup.

## Cost gate

A skill read is a model step. Before reading one, ask whether its procedure
would change the next action. If the request is a clear one-step answer, edit or
check, work directly and verify proportionally. Load a skill when the procedure
changes the plan, the checks or the approval boundary. This gate applies to
automatic selection too: a matching description is not a reason to read the
body.

The measured cost of the fixed catalogue is about 950 input tokens per turn even
when no skill is read. A loaded skill usually adds one to three model calls.
Concrete numbers and caveats are in
[../benchmarks/results/2026-12-02.md](../benchmarks/results/2026-12-02.md).

| Intent | Route |
|---|---|
| Simple question | Answer directly; no skill required |
| Unclear idea | shaping |
| Define and approve developed idea | vision |
| See proposed outcome | visualizing, return to vision |
| Save or resume decisions | sync |
| Agreed complex change | planning then executing |
| Clear small fix | Direct execution and proportional checks |
| Independent parallel work | orchestrating only if justified |
| Unexpected bug | debugging; tdd only for useful regression tests |
| Explicit test-first work | tdd |
| Structural improvement | refactoring |
| Independent review | reviewing; read-only by default |
| Completion evidence | verifying; reuse valid prior checks |
| Commit request | committing |
| Documentation | documenting |
| Project setup/audit | groundwork |
| Persistent correction | learning |
| Cleanup | tidying |
| External skill assessment | skill-finder |
| Author a skill | writing-skills |
| Improve measured skill behavior | tuning |
| Complex presentation | communicating |

Quick skips discovery for clear small changes. Standard uses only needed discovery and delivery stages. Deep adds justified delegation. Research distinguishes hypotheses, evidence and experiments without requiring software delivery.

Approval is scoped: ask once for substantive ambiguous scope; do not ask again for settled decisions. Explicit implementation requests may bypass discovery with disclosed material assumptions. If scope materially changes, seek agreement on the change only.

Read targeted files, keep one compact project state when authorized, avoid duplicated reports and re-run only relevant checks. Delegation and model effort are advisory unless runtime controls support them. No claim of token savings without measurements.

Built-in `plan`, `visualize`, `review-agent` and `skill-creator` overlap with
Foma skills. Choose one stack per project; see [compatibility](compatibility.md).
