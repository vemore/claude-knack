---
name: lancer-workflow
description: "Write and run a multi-agent workflow with the right model per task, an independent review and escalation (Sonnet high, Opus medium, Opus high). Use when the user or the project's CLAUDE.md asks for a workflow, for a task with several files, sources or independent steps."
---

# Run a workflow

The user, or a rule in the project's CLAUDE.md, must have asked for workflows. Otherwise, describe what
one would do and ask.

1. Load the `workflow-authoring` skill for the script API.
2. Find the work yourself first: files, subtasks, what depends on what. For a task with many agents,
   have the plan made by an `opus` / `medium` agent.
3. Give **every** `agent()` a `model` and an `effort`:

   | Task | Model | Effort |
   |---|---|---|
   | Mechanical, fully described (search, extraction, formatting) | `haiku` | `medium` to `high` |
   | Needs some thought (script, log analysis) | `sonnet` | `low` to `medium` |
   | Hard (design, security, personal data) or review | `sonnet` | `high` |
   | Plan of a task with many agents | `opus` | `medium` |
   | Refused in review at `sonnet` / `high` | `opus` | `medium`, then `high` |

   A table in the project's CLAUDE.md replaces this one.
4. Have every result reviewed by **another** agent, against the brief and the `review` criteria of
   `.claude/atelier.json`, on evidence (test output, screenshot, diff), not on the author's report.
5. Refused with a small fix: same model again. Much to redo: next step of the ladder. Refused at
   `opus` / `high`: stop and report the defects to the user.
6. Agents that edit the same files or share a resource (browser, device, database) run one after the
   other, or in worktrees.
7. Ask each agent what it learned. Then, yourself: facts to the wiki, procedures to skills
   (`/atelier:skill`), unrelated defects to the backlog. Merge worktree branches, test, deliver.

## Escalation with review

```js
const VERDICT = { type: 'object', required: ['ok', 'issues'], properties: {
  ok: { type: 'boolean' }, issues: { type: 'string' } } }
const LADDER = [['sonnet', 'high'], ['opus', 'medium'], ['opus', 'high']]
let issues = 'none yet'
for (const [model, effort] of LADDER) {
  const report = await agent(`${args.task}\nDefects left by the previous attempt: ${issues}`, { model, effort })
  const review = await agent(`Check the work itself, not only this report. Task: ${args.task}
Criteria: ${args.criteria}\nReport:\n${report}`, { model: 'sonnet', effort: 'high', schema: VERDICT })
  if (review?.ok) return { ok: true, model, effort, report }
  issues = review?.issues ?? issues
}
return { ok: false, issues }
```

Start lower on the ladder for a simple task.
