#!/usr/bin/env python3
"""Hooks of the knack plugin: ``session``, ``subagent`` and ``edit`` (JSON payload on stdin).

Silent, exit 0, in a project without ``.knack.json``. Never blocks a tool call.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import docs  # noqa: E402

EVENTS = {"session": "SessionStart", "subagent": "SubagentStart", "edit": "PostToolUse"}


def emit(mode, text):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": EVENTS[mode], "additionalContext": text}}))


def rules(name, conf):
    with open(os.path.join(HERE, "..", "rules", name), encoding="utf-8") as handle:
        text = handle.read()
    for key in ("wiki", "backlog", "max_lines"):
        text = text.replace("{%s}" % key, str(conf[key]))
    return text.strip()


def session(root, conf):
    index = docs.find_index(root, conf)
    lines = [rules("method.md", conf), "", "## This project"]
    lines.append("- Wiki entry point: `%s`." % index if index
                 else "- No wiki index yet in `%s/`: create it with the first page." % conf["wiki"])
    lines.append("- Open backlog entries: %d (`%s/`)." % (
        len(docs.backlog_entries(root, conf)), conf["backlog"]))
    lines.append("- Delivery: " + docs.DELIVERY[conf["delivery"]])
    if conf["language"]:
        lines.append("- Documentation language: %s, for CLAUDE.md, wiki, skills and backlog, headings included."
                     % conf["language"])
    if conf["test"]:
        lines.append("- Before a commit, run: `%s`." % conf["test"])
    if conf["review"]:
        lines.append("- A review also checks: %s." % conf["review"].rstrip("."))
    problems = docs.check(root, conf)
    if problems:
        lines.append("- Documentation problems to fix when you touch these files (%d):" % len(problems))
        lines += ["  - " + p for p in problems[:5]]
    return "\n".join(lines)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode not in EVENTS:
        return 0
    try:
        payload = json.load(sys.stdin)
    except ValueError:
        return 0
    start = payload.get("cwd") or os.getcwd()
    path = (payload.get("tool_input") or {}).get("file_path") or ""
    if mode == "edit":
        if not path.endswith(".md"):
            return 0
        path = os.path.join(start, path)
        start = os.path.dirname(path)
    root = docs.find_root(start)
    if not root:
        return 0
    try:
        conf = docs.load(root)
    except ValueError as error:
        if mode != "subagent":
            emit(mode, "knack: %s. The working method is off until it is fixed." % error)
        return 0
    if mode == "session":
        emit(mode, session(root, conf))
    elif mode == "subagent":
        text = rules("subagent.md", conf)
        if conf["language"]:
            text += "\n- Any project documentation you write is in this language: %s." % conf["language"]
        emit(mode, text)
    else:
        relative = docs.rel(root, path)
        found = [p for p in docs.check(root, conf) if p.startswith(relative + ":")]
        if found:
            emit(mode, "knack: fix this before you finish.\n" + "\n".join(found))
    return 0


if __name__ == "__main__":
    sys.exit(main())
