# Destinations for a migration

## By content

| The section says… | Destination |
|---|---|
| what the project is, its goal | CLAUDE.md |
| a prohibition or duty for every task (safety, privacy, law, "never edit X") | CLAUDE.md, word for word |
| a rule for one area only | the wiki page of that area; one line in CLAUDE.md if breaking it is costly |
| structure, architecture, API, schema, variables, history, decisions | wiki |
| how to run, test, deploy, release, import | a skill; one-line everyday commands stay in CLAUDE.md |
| a known limit or pitfall | wiki, or the known pitfalls of the skill concerned |
| to do, ideas, known bugs, roadmap | backlog; the overall direction can stay a wiki page |
| general method (keep docs current, split files, make skills, review) | already in the plugin: remove |
| the same method with another value (limit, folder, test command) | `.claude/atelier.json` |
| a method that contradicts the plugin | conflict: ask |
| what the code or a manifest already states exactly | propose deletion |

A section that mixes several of these is cut, not forced into one place.

## By layout found

- **Only a long CLAUDE.md**: keep purpose and duties, one wiki page per theme, procedures to skills.
- **`docs/` or a wiki under another name**: adopt it (`"wiki": "docs"`) and add an index. If `docs/` is
  a published site or for users, leave it alone and create `wiki/`.
- **A single `TODO.md` / `BACKLOG.md`**: one file per open item. Done items: keep those that explain a
  decision, in the wiki; the others are deletions to approve, git keeps them.
- **A task folder with its own format** (numbered files, `done/`): adopt it as it is; new entries
  follow its format, not the plugin's.
- **AGENTS.md or rules for another tool still in use**: keep the file, do not leave the same rule in
  two places: one points to the other. No longer used: treat like CLAUDE.md.
- **Nested CLAUDE.md or path-scoped `.claude/rules/`**: they load only for their folder, which is
  useful. Keep them; move out only the long factual parts.
- **A wiki and skills very close to the method** (an earlier copy of it): remove the method page and
  the local copies of plugin skills, keep the project's variants as settings or lines of CLAUDE.md.

## Never touched

README, licence, changelog, store or legal texts, vendored and generated documents, templates, content
that is the product itself (book chapters, site pages). They are listed in the plan as "left alone".
Secrets or personal data found on the way are reported to the user, not copied into the wiki.
