---
name: migrate
description: "Migrate an existing project, whatever its CLAUDE.md, rules and documentation layout, to the knack method without losing information: inventory, a plan the user approves, a migration on a branch, proof that nothing disappeared. Use when the user wants to migrate, convert or adapt an existing project to knack, or to bring its documentation in line with the method."
---

# Migrate an existing project

Aim: the project follows the method, and **every piece of information is still somewhere, or its
removal was approved**. `DOCS` below is `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/docs.py"`
(`${CLAUDE_PLUGIN_ROOT}` is two levels above this skill's folder).

## 1. Prepare

- `scripts/lib/tooling.conf` exists: the project follows **shipyard**, the other method. Stop and say so.
- Uncommitted changes, or worktrees where another session works: ask before going on.
- Note the starting commit (`BASE`), then create a branch `knack-migration`, in a worktree if
  another session uses the checkout. Nothing is written before step 4.

## 2. Inventory

1. `DOCS inventory .` lists every instruction and Markdown file, what mentions it, and the sections of the long ones.
2. Read all instruction files in full: CLAUDE.md (nested ones too), AGENTS.md, `.claude/rules/`, `.cursorrules`…
   Read enough of the other documents to classify them. Look at the existing skills, agents and hooks.
3. Find **the project's language**: the one CLAUDE.md and most of the documentation are written in, not
   the language of the code, of this skill or of the conversation. A real mix is a question for the user.
4. Find how the project works today: where tasks are listed, how it is tested, how commits are made
   (`git log`), who else reads the documents.

## 3. Plan

Give **each section** of an instruction file, and each other document, one destination
(`DOCS template destinations` prints the table and the usual cases: read it first). Two principles:

- **Adopt before moving.** A folder that already plays the role keeps its name: set `wiki` or
  `backlog` in `.knack.json`. Moving files breaks links and habits, and must earn it.
- **The project's rule wins until the user says otherwise.** A rule that contradicts the method is a
  conflict to submit, never one to settle silently.

Show the user, in this order: the project's language; the conflicts, each with a recommendation; what would be deleted and
why; the table `source section -> destination`; the resulting tree. Then ask for approval, with one
`AskUserQuestion` for the conflicts. Consent to start workflows without asking and to push without
asking are the user's: ask if the project does not already grant them.

## 4. Migrate

**Everything written in the project is in the project's language**: CLAUDE.md, wiki, skills, backlog,
headings and page names included. The plugin's templates and wording are in English: translate them.
Existing text is never translated, unless the user asked for it in the plan (then `coverage` cannot
match the translated lines: check them by hand). Names that tools rely on stay as they are
(`CLAUDE.md`, `SKILL.md`, `INDEX.md`, frontmatter keys, settings).

One commit per step, so that each can be read and undone alone:

1. **Moves only** (`git mv`), with links and mentions updated (code, CI and scripts included).
2. **Facts** to the wiki, by theme. Move the text as it is; do not summarise or reword while moving.
   Date a page with the last date its content was verified, `unknown` if nobody knows, not today's.
3. **Procedures** to skills, with exact commands. Untested ones say so at the top.
4. **Problems and tasks** to the backlog, one file each, with their original date and state.
5. **CLAUDE.md** last: purpose, rules specific to the project, one line on the method
   (model: `DOCS template CLAUDE`). Remove what the plugin already says. Write `.knack.json`, with `language`.
6. Remove project skills or scripts the plugin replaces, after moving their specific parts
   (review criteria, test command) into the settings or a project skill.

On a large project (more than about 15 documents to split), steps 2 to 4 suit a workflow, one agent
per theme with its own files, if the user agrees.

## 5. Prove

1. `DOCS check .` answers `ok`, and no new page or heading is in another language than the project's. A file that is long for a good reason goes in `exempt`.
2. `DOCS coverage BASE .` lists every old line found nowhere any more. Account for **each one**: put it
   back, or name it as reworded (where), covered by the plugin, or a deletion the user approved.
   It searches the text only: a line moved to the wrong page is not reported.
3. Run the project's tests: a script or CI job may read a moved file.
4. Have a fresh agent, given only the migrated project, answer five questions whose answers were in
   the old documents (a rule, a command, a pitfall, a decision, an open task). A wrong or slow answer
   means a bad index or a bad place: fix it.

## 6. Deliver

Report: the new tree, the settings, the lines dropped and why, conflicts and how they were settled.
**Merge only after the user has agreed**, whatever `delivery` says. The method loads at the next session start.
If the migration taught a new case, propose it with `/knack:upstream`.
