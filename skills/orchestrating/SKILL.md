---
name: orchestrating
description: Coordinate justified independent subagent assignments and synthesize their results. Use this skill alone for coordination.
---
# Delegate selectively
Default to one agent. Use subagents only for independent investigations, isolated implementation areas or an independent review when its value exceeds coordination cost. If the runtime cannot spawn agents, perform the work sequentially and say so if material.
Start with at most two workers; expand only if there are additional independent tasks and the user or runtime permits it. Never recursively spawn by default. Give each worker a compact brief: goal, relevant paths, constraints, expected evidence and write ownership. No duplicate repository scans, overlapping edits or full conversation copies.
Choose lower-cost capable models and reasoning effort when actual runtime controls allow; otherwise use current settings. Do not claim a model changed merely because a prompt requested it.
Integrate evidence in the parent agent; resolve conflicting results using tests or source inspection. Stop workers once useful output is obtained. Report material unresolved issues, not all worker transcripts.
