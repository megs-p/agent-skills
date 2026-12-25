# agent-skills

Skills for running a feature as a **product loop**. One session talks to you and holds the product. Fresh worker agents plan, build and evaluate it, and every round ends with lessons the next plan reads.

```
product session ─▶ Planner   ─ plan.md ─────────────▶ gate 1: you approve the plan
                ─▶ Builder   ─ code, decisions.md ──▶ gate 2: tests and checks green
                ─▶ Evaluator ─ eval.md ─────────────▶ gate 3: you pick merge / fix / replan
                        ▲                                           │
                        └─────────── work/lessons.md ◀──────────────┘
```

It works in any agent harness. It needs only two things:

- a way to start a worker with a fresh context: a subagent, a delegated task, a CLI run, or you pasting a brief into a new session;
- Git.

## Why it's built this way

- **You only talk to one session.** Workers never wait on you. If one needs an answer, it hands the question back and the product session asks you.
- **Files carry the work, not chat.** A worker starts with nothing but its brief and the files, so nothing depends on how a harness passes context along. And `plan.md` can be checked line by line against what got built.
- **"Done" is written before the code.** Acceptance criteria and tests come first, so the evaluation can't just describe whatever was built.
- **The evaluator has fresh eyes.** It is a new worker, on a different model when the harness allows, judging from the plan and the evidence, never from the builder's summary.
- **You decide twice**: whether to approve the plan, and what to do after the evaluation (merge, fix or replan). Everything in between runs on its own.

## The skills

| Skill | What it does |
|---|---|
| [`product-loop`](skills/product-loop/SKILL.md) | Makes the current session the product session. It writes the brief with you, starts the three workers in turn, checks every gate, and keeps a status board. [briefs.md](skills/product-loop/briefs.md) holds the worker briefs; [harnesses.md](skills/product-loop/harnesses.md) says how to start workers in T3 Code, Claude Code, Codex, from a shell, or by hand. |
| [`decision-log`](skills/decision-log/SKILL.md) | The builder's log, `work/<feature>/decisions.md`: one row per decision, with why, evidence and result. Rows are only ever added, and the log is checked against what really happened before handing back. |
| [`reflect`](skills/reflect/SKILL.md) | Turns a finished round into a few lessons, each sent to the one place that changes what the next agent does. Nothing is applied until you approve. |
| [`spec-review`](skills/spec-review/SKILL.md) | Reviews a diff on two axes: does it match the spec, and does it follow the repo's rules? It uses Matt Pocock's `code-review` when that's installed, and does the review directly when it isn't. |

Every feature gets one branch, `feat/<feature>`, its own checkout, and one folder:

```
work/
  lessons.md        ← read by every planner; grows after each evaluation
  <feature>/
    brief.md        ← product session: the what and the why
    plan.md         ← planner: the how, AC1…ACn with proofs, tests first
    decisions.md    ← builder: decision log
    eval.md         ← evaluator: verdict, criteria, findings, proposed lessons
```

## Install

**Claude Code plugin** (it updates itself):

```
/plugin marketplace add megs-p/agent-skills
/plugin install agent-skills@megs-p
```

**Files**, for any agent that reads `SKILL.md` folders (Codex, Cursor, OpenCode and others):

```bash
git clone https://github.com/megs-p/agent-skills ~/agent-skills
for s in ~/agent-skills/skills/*/; do ln -s "$s" ~/.agents/skills/; done   # or your agent's skills folder
```

**Optional:** [Matt Pocock's skills](https://github.com/mattpocock/skills) (`grill-me`, `implement`, `tdd`, `code-review`) sharpen each step. Without them, the briefs say what to do directly.

## Use

In a session on your repo:

> Kick off a product loop for *password reset by email*.

The session asks what you want, writes `brief.md`, and starts the planner. It brings you the planner's questions, then the plan to approve. The builder and the evaluator follow. After each gate, the board shows every worker, its status and its output.

Give the product session permission to edit files and run commands: in most harnesses, a worker can't have more permissions than the session that starts it.

## Credits

- [`mattpocock/skills`](https://github.com/mattpocock/skills) (MIT): the skills these build on, and the repo layout.
- [pstack](https://github.com/cursor/plugins/tree/main/pstack) by poteto, and its [Hermes port](https://github.com/Cloeille/pstack) (MIT): `decision-log` and `reflect` are rewritten from its `show-me-your-work` and `reflect`.

## License

MIT
