---
name: decision-log
description: Keep a decision log while building, one row per decision with its reason and evidence. Use when building from a plan or spec, on long or multi-step work, or when the user asks for a decision trail or build notes.
---

# Decision log

One log per piece of work, so a reviewer (the user or an evaluator thread) can see what was chosen, why, and what proves it, without reading the whole conversation.

## Where it lives

`work/<feature>/decisions.md`, next to `plan.md`. Commit it on the work's branch so it travels with the PR. If there is no `work/<feature>/` folder, create it, using the branch name as `<feature>`.

## The format

A Markdown table. The first time, write this header:

```markdown
# Decisions: <feature>

| when | step | decision | why | evidence | result |
|---|---|---|---|---|---|
```

- **when**: date and time, `2026-12-25 14:05`.
- **step**: the plan's step or criterion number (`AC3`), or `start`, `setup`, `pivot`.
- **decision**: what was chosen or done, one line.
- **why**: the reason in plain words.
- **evidence**: a pointer, never a paragraph: commit SHA, `file:line`, test name, command and its exit code, PR number, screenshot path.
- **result**: `tests green`, `test fails as expected`, `reverted`, `blocked`, `open`, `INCONCLUSIVE`.

Each cell stays on one line. Write `\|` for a pipe inside a cell.

Write rows the way you'd tell a teammate: plain words, concrete actions.

## What gets a row

Decision points, not every action:

- a fork chosen between two real options;
- a departure from the plan, with the reason (the evaluator checks these first);
- a criterion finished, with how it was verified;
- a test shown to fail before the fix, and shown to fail again when the code is broken on purpose;
- a pivot, revert or dead end, with what triggered it;
- a blocker, or a question waiting on the user.

## Rules

- **Append only.** A wrong row is fixed by a new row that supersedes it ("supersedes row of 14:05: …"). Never edit or delete a row.
- **A new run says so.** When a different thread or agent continues the work, its first row has step `start` and names the thread.

## Before handing back

Check the log against what actually happened in this run:

- every row matches a real decision or action;
- every evidence pointer resolves and shows what the row claims;
- every fork, pivot or abandoned approach that shaped the work has a row.

Fix gaps by appending rows. Done when the three checks pass. Then say in your reply where the log is.
