---
name: spec-review
description: Review a branch or PR against its spec along two axes, Spec (did it build what was asked?) and Standards (does it follow the repo's rules?). Use when the user wants to check work against its spec, plan or issue, or says "spec review" or "review since X".
---

This is Matt Pocock's `code-review` skill (github.com/mattpocock/skills) under another name, because Claude Code has a built-in `/code-review` that can hide it.

Find his skill and follow it exactly:

- as a plugin skill: `mattpocock-skills:code-review`;
- as files: `code-review/SKILL.md` in the agent skills folder, usually `~/.agents/skills/`.

Wherever it, or `implement`, says `/code-review`, use this skill.

If neither copy is installed, review the diff directly on the same two axes, each in its own pass:

1. **Spec**: for each requirement in the spec, is it implemented, partly implemented or missing? Anything built that the spec didn't ask for?
2. **Standards**: does the diff follow the repo's written rules (`AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, a coding-standards file)? Cite the rule for each finding.

Report the two lists side by side, each finding with its `file:line`.

When the work has a `work/<feature>/` folder, `plan.md` there is the spec. Also give the Spec reviewer `decisions.md`: a logged departure from the plan with a reason is a decision for the user to judge, not a silent miss.
