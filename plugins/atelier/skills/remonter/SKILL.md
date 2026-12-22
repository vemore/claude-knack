---
name: remonter
description: "Send an improvement of the working method from the current project back to the atelier plugin, so that every project gets it: generalise it, remove what is private, show the diff, open the pull request after the user's approval. Use when a rule, a skill or a check of atelier must change, or when a project skill deserves to be shared."
---

# Send an improvement to the plugin

1. **Does it belong there?** Yes if it would help a project of another kind. A value that differs
   between projects becomes a setting; anything else stays in the project.
2. **Work in a clone** of `vemore/claude-atelier`, never in the installed copy
   (`~/.claude/plugins/`), which updates overwrite. Use the user's clone if there is one next to the
   project, in a new worktree if it has changes; otherwise clone it. Start from an updated `main`.
3. **Edit** `plugins/atelier/`. Correct the existing rule rather than adding one next to it: the text
   of `rules/method.md` is loaded in every session of every project, and must stay well under 10,000
   characters. Hooks and `scripts/docs.py`: Python 3.9, standard library, with a test in `tests/test_atelier.py`.
4. **The repository is public.** Remove project, person, machine and domain names, addresses, paths,
   and any extract of private data. Read the whole diff again for this alone.
5. **Check**: `python3 -m unittest tests.test_atelier` and `claude plugin validate plugins/atelier`.
   For a skill or a hook, try it: `claude --plugin-dir plugins/atelier` in a project that uses it.
6. **Show the diff and ask for approval**, then commit on a branch, push and open the pull request.
   Merging is the user's decision.
7. After the merge: `claude plugin marketplace update claude-atelier`, then
   `claude plugin update atelier@claude-atelier`, and a new session. Then remove from the project the
   local copy that the plugin now replaces.
