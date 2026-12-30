#!/usr/bin/env python3
"""
Reads Claude Code's session logs (~/.claude/projects/*/*.jsonl) from the last few days and prints a short digest of
where agents struggled: failed tool calls, blocked commands, interrupted turns, and messages where the user corrected
or repeated themselves. Read-only. Plain code does the counting, so the agent only reads the evidence.

    python3 scan_claude_code.py [--days 7] [--projects DIR]
"""
import argparse
import collections
import json
import os
import re
import time

CORRECTION = re.compile(
    r"^(?:no\b|nope\b|wrong\b|stop\b|don'?t\b|not that\b|actually\b|why did you\b|why are you\b|i said\b|i told you\b|again\b)"
    r"|\b(?:that'?s (?:wrong|not what)|you (?:forgot|missed|didn'?t)|i asked for|undo that|revert that|still (?:broken|wrong|not))\b",
    re.IGNORECASE,
)
NOT_TYPED = re.compile(r"^\s*(?:<|Base directory for this skill|Caveat:|\[Request interrupted)")


def text_of(content) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(str(block.get("text", "")) for block in content if isinstance(block, dict) and block.get("type") == "text")
    return ""


def one_line(text: str, limit: int) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= limit else text[: limit - 1] + "…"


def kind_of_error(text: str) -> str:
    """Groups similar failures: the first line, with numbers, paths and quoted parts made general."""
    lines = [line for line in text.strip().splitlines() if line.strip()]
    # A shell failure starts with "Exit code 1": what follows says what went wrong.
    if lines and re.match(r"Exit code \d+$", lines[0].strip()):
        lines = lines[1:] or ["(no output)"]
    first = lines[0] if lines else "(empty)"
    first = re.sub(r"/[\w./~-]+", "<path>", first)
    first = re.sub(r"\d+", "N", first)
    first = re.sub(r"'[^']*'|\"[^\"]*\"|`[^`]*`", "'…'", first)
    return one_line(first, 140)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--days", type=float, default=7)
    parser.add_argument("--projects", default=os.path.expanduser("~/.claude/projects"))
    args = parser.parse_args()
    since = time.time() - args.days * 86400

    sessions = 0
    tools = collections.Counter()
    failures = collections.defaultdict(list)  # kind -> [(project, tool, example)]
    blocked = collections.Counter()
    interrupted = []
    corrections = []
    skills = collections.Counter()

    for project in sorted(os.listdir(args.projects)):
        folder = os.path.join(args.projects, project)
        if not os.path.isdir(folder):
            continue
        for name in os.listdir(folder):
            path = os.path.join(folder, name)
            if not name.endswith(".jsonl") or os.path.getmtime(path) < since:
                continue
            sessions += 1
            calls = {}
            last_said = ""
            where = re.sub(r"^-home-[^-]+(?:-on-the-fly)?-", "~/", project) if project.startswith("-home-") else project
            where = where[:60]
            for line in open(path, errors="replace"):
                try:
                    entry = json.loads(line)
                except json.JSONDecodeError:
                    continue
                kind = entry.get("type")
                message = entry.get("message") if isinstance(entry.get("message"), dict) else {}
                content = message.get("content")
                if kind == "assistant" and isinstance(content, list):
                    for block in content:
                        if block.get("type") == "tool_use":
                            tools[block.get("name", "?")] += 1
                            calls[block.get("id")] = block.get("name", "?")
                            if block.get("name") == "Skill":
                                skills[str((block.get("input") or {}).get("skill", "?"))] += 1
                    said = text_of(content)
                    if said.strip():
                        last_said = said
                elif kind == "user":
                    if isinstance(content, list):
                        for block in content:
                            if block.get("type") == "tool_result" and block.get("is_error"):
                                result = text_of(block.get("content")) or str(block.get("content"))
                                tool = calls.get(block.get("tool_use_id"), "?")
                                if "hook error" in result or "Blocked by" in result:
                                    blocked[kind_of_error(result.split(":", 2)[-1])] += 1
                                else:
                                    failures[kind_of_error(result)].append((where, tool, one_line(result, 200)))
                    typed = text_of(content)
                    if "[Request interrupted" in typed:
                        interrupted.append((where, one_line(last_said, 160)))
                    elif typed.strip() and not NOT_TYPED.match(typed) and CORRECTION.search(typed[:300]):
                        corrections.append((where, one_line(typed, 240), one_line(last_said, 200)))

    print(f"# Friction digest: {sessions} sessions in the last {args.days:g} days\n")
    print("## Most used tools\n")
    print(", ".join(f"{name} {count}" for name, count in tools.most_common(15)) or "none")
    print("\n## Skills used\n")
    print(", ".join(f"{name} {count}" for name, count in skills.most_common()) or "none")
    print("\n## Failed tool calls, most common kinds first\n")
    for kind, seen in sorted(failures.items(), key=lambda item: -len(item[1]))[:20]:
        where, tool, example = seen[0]
        print(f"- {len(seen)}× {tool}: {kind}\n  e.g. {where}: {example}")
    print("\n## Blocked by hooks\n")
    for reason, count in blocked.most_common(10):
        print(f"- {count}× {reason}")
    print(f"\n## Turns the user interrupted ({len(interrupted)})\n")
    for where, said in interrupted[-15:]:
        print(f"- {where}: the agent had just said: {said}")
    print(f"\n## Messages that look like corrections ({len(corrections)})\n")
    for where, typed, said in corrections[-25:]:
        print(f"- {where}\n  user: {typed}\n  after: {said}")


if __name__ == "__main__":
    main()
