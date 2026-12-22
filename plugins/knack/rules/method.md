# Working method (knack plugin)

The project's own CLAUDE.md wins wherever it says otherwise. These instructions are in English; the project's documentation (CLAUDE.md, wiki, skills, backlog) is written in **the project's language**: the one given below, otherwise the one its documentation already uses.

## Where each thing goes
| What you have | Where it goes |
|---|---|
| A fact: format, path, constraint, pitfall, decision and its reason | `{wiki}/`, in the page of its theme |
| A way of doing something that will come up again | a skill, `.claude/skills/<name>/SKILL.md` |
| A step with no judgement in it | a script, called by the skill |
| A problem that needs thought or a decision | `{backlog}/`, one file per problem |
| A rule that applies to every task | `CLAUDE.md`, kept short |

## Wiki
- Before a task, read the wiki index, the pages of the subject, and the list of project skills.
- Everything learned goes into the wiki during the task, not at the end. Correct or delete what became false.
- Write only what was observed; otherwise write `unknown`. Date each page (`> Updated: YYYY-MM-DD`, in the project's language).
- A page added, moved or deleted is reflected in its index.
- No Markdown file of the project's method exceeds {max_lines} lines. Beyond that, split by theme, in a subfolder with its own index if useful.

## Skills
- **Create** one as soon as a procedure will probably be needed again, from what was really done and worked in the session, never from what should work.
- **Improve** one the moment its execution fails, misleads or needs a workaround: fix the step itself, and add a dated line under its known pitfalls. Do it before moving on.
- Look for an existing skill to extend before adding one. A skill links to the wiki for facts instead of copying them.
- How: `/knack:skill`.

## Backlog
- A defect found in passing, unrelated to the task: fix it now if it is trivial (typo, dead link); otherwise write a backlog entry and carry on with the task.
- One file per problem, with the evidence, why it is not trivial, and options. Delete it, or mark it resolved, in the commit that solves it.
- Format and sorting: `/knack:backlog`.

## Multi-agent workflows
- For a somewhat complex task (several files, sources or independent steps), use a workflow when the user or the project's CLAUDE.md asks for it. How, with the model per task and the escalation: `/knack:workflow`.
- Work done by an agent is reviewed by another agent.

## Method itself
A defect or improvement that would help every project belongs in the plugin: propose `/knack:upstream`. Never edit the installed copy of the plugin.
