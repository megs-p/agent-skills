# agent-skills

Skills for running a feature as a loop of separate agent threads: one thread holds the product, and three others plan, build and evaluate it. Each round ends with lessons that the next plan reads.

```
product thread ─▶ Planner   ─ plan.md ─────────────▶ gate 1: you approve the plan
               ─▶ Builder   ─ code, decisions.md, PR ▶ gate 2: tests and checks green
               ─▶ Evaluator ─ eval.md, lessons ─────▶ gate 3: you pick merge / fix / replan
                       ▲                                            │
                       └──────── work/lessons.md ◀──────────────────┘
```

## Why separate threads

- **Hand over through files, not chat.** When work moves to a new thread or model, only a short summary of the conversation goes with it. A `plan.md` arrives complete, and can be checked line by line against what was built.
- **Write "done" before the code.** Acceptance criteria and tests come first, so the evaluation can't just describe whatever got built.
- **Evaluate with fresh eyes.** The evaluator is a new thread on a different model. It works from the plan and the evidence, never from the builder's own summary.
- **You are the gate twice**: after the plan, and after the evaluation. Everything in between runs on its own.

## The skills

| Skill | What it does |
|---|---|
| [`product-loop`](skills/product-loop/SKILL.md) | Makes the current thread the product thread. It launches the planner, builder and evaluator threads in [T3 Code](https://github.com/pingdotgg/t3code), checks each gate, and keeps a status board. |
| [`decision-log`](skills/decision-log/SKILL.md) | The builder's log, `work/<feature>/decisions.md`: one row per decision, with why, evidence and result. Rows are only ever added, and the log is checked against what really happened before handing back. |
| [`reflect`](skills/reflect/SKILL.md) | Turns a finished round into a few lessons, each sent to the one place that changes what the next agent does. Nothing is applied until you approve. |
| [`spec-review`](skills/spec-review/SKILL.md) | Matt Pocock's two-part `code-review` (does it match the spec? does it follow the repo's rules?) under a name that doesn't clash with Claude Code's built-in `/code-review`. |

Every feature gets one branch, `feat/<feature>`, and one folder:

```
work/
  lessons.md          ← read by every planner, written by reflect
  <feature>/
    plan.md           ← planner: goal, out of scope, AC1…ACn with proofs, tests first
    decisions.md      ← builder: decision log
    eval.md           ← evaluator: verdict, criteria table, findings, cost
```

## Install

These skills build on [Matt Pocock's skills](https://github.com/mattpocock/skills) (`grill-me`, `implement`, `tdd`, `code-review`). Install those first.

**Claude Code plugin** (it updates itself):

```
/plugin marketplace add megs-p/agent-skills
/plugin install agent-skills@megs-p
```

**Files**, for any agent that reads `SKILL.md` folders: clone the repo and link each folder in `skills/` into your agent's skills folder:

```bash
git clone https://github.com/megs-p/agent-skills ~/agent-skills
for s in ~/agent-skills/skills/*/; do ln -s "$s" ~/.claude/skills/; done   # Claude Code
for s in ~/agent-skills/skills/*/; do ln -s "$s" ~/.agents/skills/; done   # Codex and others
```

## Use

In a T3 Code thread on your repo:

> Kick off a product loop for *password reset by email*.

The thread asks a few questions, then launches **Plan**. You answer the planner's questions in its own thread. Back in the product thread, you approve the plan, and **Build** and then **Evaluate** follow. After each gate, the board shows every thread, its status and its output.

Give all four threads the same permission mode (Full access works best): a launched thread can't have more permissions than the thread that launched it, and threads report back by messaging the product thread.

Without T3 Code, `product-loop` gives you the three filled-in briefs from [briefs.md](skills/product-loop/briefs.md) to paste into three sessions yourself.

## Credits

- [`mattpocock/skills`](https://github.com/mattpocock/skills) (MIT): the skills these build on, and the repo layout.
- [pstack](https://github.com/cursor/plugins/tree/main/pstack) by poteto, and its [Hermes port](https://github.com/Cloeille/pstack) (MIT): `decision-log` and `reflect` are rewritten from its `show-me-your-work` and `reflect`.

## License

MIT
