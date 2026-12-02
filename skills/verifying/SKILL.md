---
name: verifying
description: Verify acceptance criteria and relevant checks for a completed implementation; not independent code review or bug diagnosis.
---
# Verify outcomes
Map acceptance criteria to executed tests, observed behavior or static inspection. Start at the named files or checks. Combine small independent assertions into one check when they share setup. Reuse valid check results for unchanged code; rerun affected checks after changes, and broader checks where risk warrants. For visual work compare real rendered output with the approved concept if possible. Static inspection is not runtime verification. Repair within scope and recheck, or report a concrete blocker. Stop when evidence is sufficient. Report delivered, verified and material gaps; no automatic commit or push.
