---
name: refactoring
description: Improve code structure without changing behavior or expanding the agreed scope.
---
# refactoring
Identify the specific structural problem and check existing behavior with tests. Make the smallest independently verifiable changes; prefer deleting unnecessary abstractions. Preserve public interfaces unless explicitly approved. Run targeted tests after risky edits and relevant final checks. Do not weaken assertions or mix feature changes into refactoring. Report any observed unrelated defect separately.
