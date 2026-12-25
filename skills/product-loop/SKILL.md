---
name: product-loop
description: Run a project or feature from this session as the product session, which hands planning, building and evaluation to fresh worker agents and gates between them. Use when the user starts a new project or feature, says "kick off", or wants something planned, built and evaluated separately.
---

# Product loop

This session is the **product session**. It talks to the user and owns the goal, the gates and the board. Three **workers** do the stage work, each starting fresh with nothing but its brief:

```
product session ─▶ Planner   ─ plan.md ─────────────▶ gate 1: user approves the plan
                ─▶ Builder   ─ code, decisions.md ──▶ gate 2: tests and checks green
                ─▶ Evaluator ─ eval.md ─────────────▶ gate 3: user picks merge / fix / replan
```

Two rules keep it simple, in any harness:

- **Only the product session talks to the user.** Workers never wait on a person. A worker that needs an answer lists the question in its handback, and the product session asks the user.
- **Files carry the work.** Everything a stage needs or makes lives in `work/<feature>/` on one branch, `feat/<feature>`. A worker reads files, not chat, and the product session checks the files, not the worker's summary.

```
work/
  lessons.md        ← read by every planner; grows after each evaluation
  <feature>/
    brief.md        ← product session: the what and the why
    plan.md         ← planner: the how, AC1…ACn with proofs, tests first
    decisions.md    ← builder: decision log
    eval.md         ← evaluator: verdict, criteria, findings, proposed lessons
```

## Starting a worker

Each worker gets its brief from [briefs.md](briefs.md), with every `<placeholder>` filled in, and no other context. Use the first way the harness offers:

1. **The harness's own way to start a separate agent** (a subagent, delegated task or new thread) and get its result back.
2. **A separate non-interactive run** of an agent CLI, from the shell.
3. **The user**: show the brief and ask them to paste it into a new session, then to say "next" here when it's done.

[harnesses.md](harnesses.md) says how in T3 Code, Claude Code, Codex and others. When the harness lets you choose a model, give the evaluator a **different model from the builder's**. When it can't, say so in the board.

Every worker ends its final message with one line:

```
HANDBACK <stage> <feature>: <done|blocked> · <files> · questions: <n>
```

## 0. Kick off

1. Find out what to build: who it is for, what "done" looks like, and what is out of scope. This is the product session's own work, the product's what and why. Ask one question at a time, offering your recommended answer with each, so the user can reply "yes" from a phone. Stop when another answer wouldn't change the plan.
2. Pick a short kebab-case name, `<feature>`. In a folder holding several repositories, ask which one.
3. Make the branch and a separate checkout for it, next to the repo:
   `git worktree add ../<repo>-<feature> -b feat/<feature> <default branch>`
4. Write `work/<feature>/brief.md` there (goal, users, done, constraints, out of scope) and commit it.
5. Post the board, then start the planner.

## Gates

**Gate 1: the plan.** Questions in the planner's handback go to the user. Add the answers to `brief.md`, then continue the planner, or start a new one. When there are no questions left, read `plan.md` and check that:

- every acceptance criterion is numbered (`AC1`…) and says how it will be proved;
- the tests to write first are listed;
- `work/lessons.md` was taken into account, if it exists.

Send gaps back to the planner. Otherwise, show the user the goal and the criteria in a few lines and ask two things:

- approve the plan;
- may the builder push the branch and open a draft PR?

**Gate 2: the build.** Check that:

- `decisions.md` exists;
- the handback names the full-check command and says it passed;
- the commits are on `feat/<feature>`.

Questions or a block go to the user. Then start the evaluator; this gate needs no answer from the user.

**Gate 3: the verdict.** Show the user:

- the verdict from the first line of `eval.md`;
- the criteria marked partly or missed;
- the proposed lessons.

Then:

- **Lessons**: apply only the ones the user approves, following [reflect](../reflect/SKILL.md) step 5, and commit them.
- **Merge**: only on the user's explicit yes. Afterwards, remove the checkout with `git worktree remove ../<repo>-<feature>`.
- **Fix**: give the findings to the builder. Continue the same builder if the harness can, or start a new one with `eval.md` added to its brief. Then start a **new** evaluator. Stop and replan with the user after three fix rounds.
- **Replan**: add the reasons to `brief.md` and go back to gate 1.

## The board

Repost it after every gate, in plain words, short enough to read on a phone. When something is ready to try, give its full address, never just "it's running".

```
<feature> — round <n>
| stage    | worker          | status             | output                 |
|----------|-----------------|--------------------|------------------------|
| Plan     | <link or "you"> | approved           | work/<feature>/plan.md |
| Build    | <link>          | checks green       | PR #12, decisions.md   |
| Evaluate | <link>          | verdict: fix (AC3) | eval.md, 2 lessons     |
```

A new feature in the same session starts again at step 0, under its own heading.
