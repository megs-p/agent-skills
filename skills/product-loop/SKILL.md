---
name: product-loop
description: Run a project or feature from this thread as the product thread, which launches and gates a planner, a builder and an evaluator thread in T3 Code. Use when the user starts a new project or feature, says "kick off", or wants something planned, built and evaluated in separate threads.
---

# Product loop

This thread becomes the **product thread**. It holds the goal, the gates and the board, and hands every stage to its own thread with fresh context:

```
product thread ─▶ Planner   ─ plan.md ─────────────▶ gate 1: the user approves the plan
               ─▶ Builder   ─ code, decisions.md, PR ▶ gate 2: tests and checks green
               ─▶ Evaluator ─ eval.md, lessons ─────▶ gate 3: the user picks merge / fix / replan
```

The stages hand over through files on one feature branch, `feat/<feature>`, in `work/<feature>/`. The next thread reads the files, never a summary.

The product thread keeps its context for the product: it plans, codes and evaluates nothing itself.

## What it needs

- **T3 Code**, for `t3_thread_list`, `t3_thread_launch`, `t3_thread_send`, `t3_thread_read` and `orchestrator_capabilities`. Without them, fill in the three briefs from [briefs.md](briefs.md) and give them to the user to paste into three new sessions, in order.
- **Skills**: Matt Pocock's `grill-me`, `implement`, `tdd` and `code-review` (github.com/mattpocock/skills), plus `decision-log`, `reflect` and `spec-review` from this collection.
- **A Git repository.** In a project with several repositories, ask which one this feature belongs to.
- **One permission mode for all four threads**, for example Full access. A launched thread can't have more permissions than the thread that launched it, and a thread can only message threads whose mode is within its own. That message is how a stage reports back.

## 0. Kick off

1. Ask for the feature in a sentence or two: who it is for and what "done" looks like. Keep this short: the planner does the depth.
2. Pick a short kebab-case name, `<feature>`.
3. Call `t3_thread_list` once. Note `currentThreadId` (this product thread), `projectId`, and the environment id: the first id in a thread `link` (`t3-thread://v2/<environmentId>/<threadId>`).
4. Call `orchestrator_capabilities` and pick the models:
   - planner: the strongest available;
   - builder: the strongest, or the user's choice;
   - evaluator: **a different model from the builder's**, from another provider if one is signed in.
5. Post the board (below), then launch the planner.

## Launching a stage

Use `t3_thread_launch` with:

- `title`: `<feature> · Plan`, `· Build` or `· Evaluate`;
- `projectId`, `runtimeMode` (the shared mode) and `modelSelection`;
- `delegatedFrom`: this thread's environment id, thread id and title;
- `notifyOnCompletion: true`;
- `message`: the stage's brief from [briefs.md](briefs.md), with every `<placeholder>` filled in.

Workspace:

- **Planner**: `workspaceStrategy` `{type: "worktree", branch: "feat/<feature>"}`. Base it on `origin/<default branch>` with `startFromOrigin: true`, or on the local default branch when there is no remote.
- **Builder and Evaluator**: `{type: "existing_worktree", worktreePath: <the planner thread's worktreePath>}`, read from `t3_thread_read` on the planner thread.

Every brief ends with the handback rule. A stage that finishes sends this thread one line: `HANDBACK <stage> <feature>: <status> · <files> · <PR>`. A stage thread can report the same line in its own final message if the send is refused, and the user can always say "next" here. Either way, check the stage's files before acting on its word.

Mention every thread by its `link`. Wait for handbacks; if the user asks for status, read the stage thread once.

## Gates

**Gate 1: the plan.** Read `work/<feature>/plan.md` in the worktree. Check that:

- every acceptance criterion is numbered (`AC1`…) and says how it will be proved;
- the tests to write first are listed;
- "out of scope" is filled in;
- `work/lessons.md` was taken into account, if it exists.

Send gaps back to the planner thread. Otherwise, show the user the goal and the criteria in a few lines and ask two things:

- approve the plan;
- may the builder push the branch and open a draft PR?

Launch the builder only after a yes, with that answer filled into its brief.

**Gate 2: the build.** On the builder's handback, check that:

- `decisions.md` exists;
- the builder reports the full checks green, with the command it ran;
- the PR is open, if one was allowed.

If any of these fail, send the gaps back to the builder thread. When they pass, launch the evaluator and tell the user; this gate needs no answer from them.

**Gate 3: the verdict.** Show the evaluator's verdict, the criteria it marked partly or missed, and the lessons it filed. Then ask: merge, fix or replan?

- **Merge**: only on the user's explicit yes. Mark the PR ready and merge it, or tell the user how to.
- **Fix**: send the findings to the **same** builder thread with `t3_thread_send`, then launch a **new** evaluator thread for the next round. Stop and replan with the user after three fix rounds.
- **Replan**: send the reasons to the planner thread, then run gate 1 again.

## The board

Repost it after every gate, so the user can see the state at a glance on a phone:

```
<feature> — round <n>
| stage    | thread | status              | output                  |
|----------|--------|---------------------|-------------------------|
| Plan     | <link> | approved            | work/<feature>/plan.md  |
| Build    | <link> | checks green        | PR #12, decisions.md    |
| Evaluate | <link> | verdict: fix (AC3)  | eval.md, 2 lessons      |
```

A new feature in the same product thread starts again at step 0, and gets its own rows under its own heading.
