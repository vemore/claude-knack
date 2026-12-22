---
name: backlog
description: "Write, sort or work through the project's backlog, one file per problem. Use to record a defect found in passing or an idea to decide later, to review what is still open, or to pick and close an entry, in a project that uses the knack method."
---

# Backlog

The folder is `backlog` in `.knack.json` (default `backlog/`). Its `README.md` gives the
format; if the project has its own, follow it. No README: write one from the output of
`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/docs.py" template backlog`, translated into the
project's language.

## Record a problem

1. Trivial and safe (typo, dead link, duplicate): fix it now, no entry.
2. Search the folder for the same problem; if found, add the new evidence to it.
3. Otherwise create `YYYY-MM-DD-short-subject.md`: what was seen and where, the evidence, why it is
   not trivial, options. Enough for a session that knows nothing of this one. No secrets or personal data.
4. Return to the task in progress, and mention the entry in the final report.

A problem in another project is recorded as "to pass on to <project>": do not modify that project.

## Sort

For each open entry, check it **against the current state of the code**, not against its text: already
solved, obsolete, duplicate, needs a decision, ready. Show the table, with a recommended order. The
user decides what is deleted and what comes first.

## Work on an entry

1. Reproduce or confirm the observation first. If it needs a decision, ask for it before coding.
2. In the commit that solves it, delete the entry (or mark it resolved, if the project keeps them).
3. What the solution taught goes to the wiki: the deleted entry must not be its only trace.
