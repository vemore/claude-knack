---
name: skill
description: "Create a project skill from a procedure that just worked, or improve one that failed, misled or needed a workaround. Use when a way of doing something will come up again, when the execution of a project skill did not give the expected result, or when the user asks to make or fix a project skill."
---

# Create or improve a project skill

## Which form

- A fact, with nothing to do: a wiki page, not a skill.
- The same commands every time, with no judgement: a script with explicit parameters, and a short
  skill that says when to run it and how to check its output.
- Steps that need judgement: a skill.
- Done once and unlikely to come back: nothing.

## Create

1. Read the descriptions in `.claude/skills/`. If one is close, extend it.
2. Go back over **what was really done** in the session: keep the commands that worked, exactly as run,
   and turn the failed attempts into pitfalls. Do not write a step that was not executed; if one is
   needed, mark it "not tested".
3. Write `.claude/skills/<name>/SKILL.md`, in the project's language, headings included:

   ```markdown
   ---
   name: <same as the folder>
   description: <what it does. When to use it, in the words the user would use.>
   ---

   # <Title>

   ## Steps
   1. <action, exact command, expected result>

   ## Check
   <how to know that it worked>

   ## Known pitfalls
   - YYYY-MM-DD: <symptom, cause, what to do>
   ```

   The description decides whether the skill is ever loaded: say when to use it, not only what it is.
4. Link to the wiki for context. Beyond the line limit, move the detail to another file of the folder.
5. Reread it as a session that knows nothing: paths, prerequisites, order. No secrets.

## Improve

As soon as the workaround is found, before going on with the task:

1. Find why the skill failed: wrong step, missing prerequisite, changed environment, ambiguous
   wording, or a skill that was not triggered (then the description is at fault).
2. **Correct the step itself**, so that the next run does not meet the problem; add the dated pitfall
   only if the reason is not obvious from the step.
3. Delete what became false, and pitfalls that can no longer happen. A skill is not a log.
4. Run the corrected step again if it is safe to do so, otherwise say it was not tested.
5. The skill belongs to a plugin: do not edit the installed copy. For knack, `/knack:upstream`;
   otherwise tell the user.
