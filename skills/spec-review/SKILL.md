---
name: spec-review
description: Review a branch or PR against its spec along two axes, Spec (did it build what was asked?) and Standards (does it follow the repo's rules?). Use when the user wants to check work against its spec, plan or issue, or says "spec review" or "review since X".
---

# Spec review

Two separate reviews of one diff, reported side by side. Keep them apart, in two workers if the harness can start them or in two passes if not, so one doesn't colour the other.

## 1. Pin the diff

Take the base the user gives (a branch, tag or commit). With none, use the default branch. Run `git diff <base>...HEAD` and `git log <base>..HEAD --oneline`. If the base doesn't resolve or the diff is empty, say so and stop.

## 2. Find the spec and the standards

- **Spec**: `work/<feature>/plan.md` if it exists, otherwise an issue named in the commits, or a path the user gives. Read `work/<feature>/decisions.md` too: a departure from the plan that was logged with a reason is a decision for the user to judge, not a silent miss. With no spec, say so and review Standards only.
- **Standards**: the repo's written rules: `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, a coding-standards file. When the repo documents nothing, use this baseline:
  - names that don't say what a thing is or does;
  - the same logic written twice;
  - a function doing several jobs;
  - dead or unreachable code;
  - a test that would still pass if the code were broken;
  - a comment that only restates the code.

  A written repo rule always beats the baseline. Skip anything a linter or type check already enforces.

## 3. Review

- **Spec**: for every requirement or acceptance criterion, is it met, partly met or missing? Point to the code and the test that prove it. Also list anything built that the spec didn't ask for.
- **Standards**: every place the diff breaks a rule, citing the rule.

## 4. Report

Two lists, Spec and Standards. Every finding has its `file:line` and one line on why it matters, most serious first. End with a one-line verdict for each axis.
