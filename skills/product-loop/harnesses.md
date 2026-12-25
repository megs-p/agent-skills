# Starting workers in each harness

Any way of starting a worker works if it gives the worker:

- a fresh context, holding only its brief;
- permission to edit files and run commands in the worktree;
- a way back: its final message reaches the product session, or the user relays it.

Pick the first row that matches the harness you are in. Each worker gets its working folder from its brief.

| Harness | Start a worker | Pick its model | How the result comes back |
|---|---|---|---|
| **T3 Code** | `delegate_task`, `mode: "async"`, `role` set to `design`, `implementation` or `review`, and the brief as `task` | `target` (`orchestrator_capabilities` lists the models; another provider when one is signed in) | T3 wakes the product thread when the child finishes; read it with `t3_thread_read`. The user can watch each child live on their phone. |
| **Claude Code** | the Agent tool with the brief as `prompt`, `subagent_type: "general-purpose"` | `model` | the tool's result |
| **Codex** | spawn a subagent with the brief, then wait for it | the subagent's model setting, where offered | the subagent's result |
| **Any agent with a shell** | `claude -p "<brief>" --model <model> --permission-mode acceptEdits`, run from the worktree, or `codex exec -C <worktree> -m <model> -s workspace-write "<brief>"` | `--model` / `-m` | the command's output. Run it in the foreground and let it end on its own. |
| **None of these** | show the user the filled-in brief to paste into a new session in the worktree | the user's choice | the user says "next" |

Notes:

- **Permissions.** A worker usually can't have more permissions than the session that starts it. The builder needs to edit files and run tests, so give the product session at least that much.
- **Evaluator on a different model.** If only one model is available, run the evaluator anyway and say so on the board.
- **Continuing a builder for a fix round.** If the harness can send a new message to a finished worker (`t3_thread_send` in T3 Code), do that. It keeps the builder's context. Otherwise start a new builder with `eval.md` in its brief.
- **Reading earlier sessions.** The evaluator's brief lists how to read the planner's and builder's sessions when the harness allows it (`t3_thread_read` with their thread ids in T3 Code). Elsewhere, the files are enough.
