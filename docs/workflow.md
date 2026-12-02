# Workflow and token policy

Quick: clear small fix → execute → verify. No mandatory discovery or project files.
Standard: shaping → vision → visualizing if useful → sync → planning → executing → verifying.
Deep: same workflow with selective independent delegation and risk-based testing.
Research: shape question, distinguish assumptions and evidence, agree success criteria, plan experiments, verify evidence. No mandatory software build.

Stage gates are semantic: skip completed stages. User can explicitly ask to execute with unresolved assumptions disclosed. No production code for a substantial ambiguous feature before agreement. Prototype code is allowed when requested and labeled.

Budget policy:
- One question about the most consequential uncertainty per round; do not repeat known answers.
- Reuse state; update only changed decisions and avoid full transcript replay.
- Read file paths and relevant ranges rather than full repositories where possible.
- One agent by default; up to two initially for independent tasks. This is a soft instruction, not a runtime limit.
- Model/effort selection is advisory unless real controls exist.
- Report evidence, not duplicated planning. Stop when acceptance checks pass.
- Compare end-to-end usage and rework against baseline; no guaranteed savings.

The workflow is a skill-guided convention, not a hard runtime enforcement mechanism.
