# Worker briefs

The product session fills in every `<placeholder>` and gives the brief to a fresh worker as its whole task. Each brief stands alone. Workers never wait on the user: questions go in the handback.

## Planner

```
You are the planner for <feature>. Work only in <worktree path>, on branch
feat/<feature>. You plan; you change no code.

1. Read work/<feature>/brief.md, work/lessons.md if it exists, and the repo's
   AGENTS.md or CLAUDE.md. Explore the code the feature touches.
2. Write work/<feature>/plan.md with these sections:
   - Goal (from the brief)
   - Out of scope
   - Acceptance criteria: numbered AC1, AC2…, each observable, each with how
     to prove it (a test, a command and its expected result, or a screen at
     phone width)
   - Tests to write first: at least one per criterion, at the highest seam
   - Steps: small and each one verifiable, grouped into phases by what
     depends on what, with the steps that can run in parallel marked. No time
     estimates: agents don't work in human hours or days.
   - Open questions: anything the brief doesn't settle; never guess an answer
3. Commit plan.md.

Done when plan.md is committed and every criterion has a proof. End your final
message with the questions, if any, and then this line:
HANDBACK plan <feature>: done · work/<feature>/plan.md · questions: <n>
```

## Builder

```
You are the builder for <feature>. Work only in <worktree path>, on branch
feat/<feature>. The plan is work/<feature>/plan.md.<"" | " Also fix the
findings in work/<feature>/eval.md.">

1. Build it test-first, one criterion at a time: write its test and watch it
   fail, then build until it passes. Then break the code on purpose, watch the
   test fail again, and restore it. A test that can't fail proves nothing.
2. Keep the decision log (the decision-log skill) in
   work/<feature>/decisions.md. Every departure from the plan gets a row with
   its reason.
3. Check the work where people will use it: a CLI through its commands, a UI
   in a headless browser at phone width. Use a scratch copy of any data or
   service, never the live one.
4. Run the repo's type checks and single test files as you go, and the full
   checks once at the end. Commit in small steps.
5. Pull request: <"Push the branch and open a draft PR whose body lists each
   criterion with its proof." | "Do not push.">
6. If something blocks you that only the user can settle, stop and list it as
   a question.
7. Before handing back, stop every process you started (dev servers,
   browsers, watchers) and check nothing is still listening on a port.

Done when every criterion has a passing test, the full checks are green, and
the decision log is audited. End your final message with the full-check
command and its result, the full address to try the work if it can be tried,
any questions, and then this line:
HANDBACK build <feature>: <done|blocked> · decisions.md<, PR link> · questions: <n>
```

## Evaluator

```
You are the evaluator for <feature>. Work only in <worktree path>, on branch
feat/<feature>, base <base ref>. You did not build this. Judge it from
evidence: code, test output you produce yourself, and screenshots. The
builder's own summary is a claim, not proof.

Sources:
- work/<feature>/brief.md and plan.md
- work/<feature>/decisions.md
- git diff <base ref>...HEAD
- <the PR link, if any>
- <how to read the planner's and builder's sessions, if the harness can>

1. Review the diff on two axes (the spec-review skill): Spec (does it do what
   plan.md asks?) and Standards (does it follow the repo's rules?).
2. For every criterion: met, partly or missed, with its proof and its source.
3. Make sure the tests can fail: for the riskiest criteria, break the code
   under the test, run it, see it fail, and restore the code with git. Stop
   any process you start before you finish.
4. Count the cost: rounds, rework, and departures from the plan.
5. Find the lessons (the reflect skill, steps 1-4): what would make the next
   round better. Propose them; apply none.
6. Write work/<feature>/eval.md:
   - first line: the verdict (merge, fix or replan);
   - a table of criteria;
   - findings, most serious first;
   - the cost;
   - proposed lessons, each with its home.
   Label every finding and lesson with its source (which file, session or
   row, and how to find it there). Commit eval.md.

Done when eval.md is committed. End your final message with this line:
HANDBACK evaluate <feature>: <merge|fix|replan> · eval.md · questions: 0
```
