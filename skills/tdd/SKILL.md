---
name: tdd
description: Implement nontrivial behavior or regression fixes test-first with small red-green cycles.
---
# tdd
Choose a public test seam and derive expected results from the specification or independent calculation. Write one test; verify it fails for the intended missing behavior rather than setup failure. Make the minimum implementation change and verify it passes. Repeat and run relevant integration checks. Do not weaken tests to obtain green. For trivial copy or config changes avoid unnecessary test scaffolding.
