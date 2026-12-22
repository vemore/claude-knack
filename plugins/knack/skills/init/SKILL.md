---
name: init
description: "Set up the knack working method in a new or almost undocumented project: .knack.json, a short CLAUDE.md, the wiki index and the backlog. Use when the user asks to set up knack or its method in a project. For a project that already has its own CLAUDE.md rules or documentation, use migrate."
---

# Set up the method in a project

`${CLAUDE_PLUGIN_ROOT}` is two levels above this skill's folder if the shell does not expand it.

1. **Is this the right skill?** Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/docs.py" inventory .`
   - A CLAUDE.md with real content, or existing documentation beyond a README: use `/knack:migrate`.
   - `scripts/lib/tooling.conf` exists: the project follows **shipyard**, whose wiki, backlog and
     delivery differ. Say so and stop; a project follows one of the two.
2. **Ask once** (one `AskUserQuestion`), only for what the project does not already tell:
   - the documentation language, only if the README, the code comments and the user's own messages
     do not agree on one;
   - delivery: `ask`, `commit` or `push` (meaning in the table below);
   - whether a somewhat complex task may start a multi-agent workflow without asking each time.
3. **Write**, replacing nothing that exists. The plugin's templates are in English: translate them,
   headings included, into the project's language.
   - `.knack.json`, with `language` and the keys that differ from the defaults;
   - `CLAUDE.md`, from the output of
     `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/docs.py" template CLAUDE`. If the user agreed to workflows, add the rule in their
     name: "As soon as a task is somewhat complex, start a dynamic workflow (`Workflow` tool); this
     rule is my explicit request." It must live here: the plugin cannot give that consent;
   - `wiki/INDEX.md`, with a first page only if there is already a fact to record;
   - `backlog/README.md`, from the output of the same command with `backlog`.
4. **Check**: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/docs.py" check .` answers `ok`.
5. Commit as the chosen delivery allows. Tell the user the method loads at the next session start.

## Settings: `.knack.json`

| Key | Default | Meaning |
|---|---|---|
| `wiki` | `"wiki"` | wiki folder |
| `backlog` | `"backlog"` | backlog folder |
| `max_lines` | `100` | limit per Markdown file (CLAUDE.md, wiki, skills, backlog) |
| `exempt` | `[]` | patterns of files left out of the checks, e.g. `"wiki/generated/*"` |
| `delivery` | `"ask"` | `ask`: commit when asked; `commit`: commit finished tasks; `push`: commit and push them |
| `test` | `""` | command to run before a commit |
| `language` | `""` | documentation language, e.g. `"French"`; empty: the one the documentation already uses |
| `review` | `""` | what a review must also judge in this project |
