# knack

A [Claude Code](https://code.claude.com) plugin that gives all your projects **the same light working method**, and keeps it up to date everywhere. What worked once becomes a habit.

- **Wiki**: everything learned is written down, dated, in the page of its theme; `unknown` rather than a guess.
- **Skills**: a procedure that will be needed again becomes a skill; a skill that fails is fixed at once.
- **Backlog**: a trivial defect is fixed on the spot, any other gets its own file.
- **Multi-agent workflows**: the right model per task, an independent review, an escalation.
- **Short files**: at most 100 lines per Markdown file of the method (adjustable), split by theme.

The plugin speaks English; **the documentation it writes is in your project's language**.

## Install

```text
/plugin marketplace add https://github.com/vemore/claude-knack
/plugin install knack@claude-knack
```

Installed for the user, the plugin is available everywhere and **its hooks stay silent** in a project without `.knack.json`. It needs Python 3.9 or later, and git.

## Use

| Command | Role |
|---|---|
| `/knack:init` | set up a new or almost undocumented project |
| `/knack:migrate` | migrate an existing project, whatever its `CLAUDE.md` and documentation |
| `/knack:skill` | create a project skill, or improve one that failed |
| `/knack:backlog` | record a problem, sort, work on an entry |
| `/knack:workflow` | run a workflow with models, review and escalation |
| `/knack:upstream` | send an improvement useful to every project back to this repository |

### Migrate an existing project

1. **Inventory** of all instructions and documents, and of the project's language.
2. **Plan**: one destination per section (`CLAUDE.md`, wiki, skill, backlog, setting, deletion). Existing folders are adopted rather than moved. A project rule that contradicts the method is submitted to you.
3. **Migration** on a branch, after your approval, one commit per step.
4. **Proof**: a tool lists every line of the old documentation that is nowhere any more, and a fresh agent answers questions about the migrated project.
5. **Merge** only after your approval.

## What lives where

| In the plugin | In the project |
|---|---|
| The common rules, injected at the start of each session and summarised for subagents | A short `CLAUDE.md`: purpose and rules of the project |
| The method skills | The project's own skills, wiki and backlog |
| The check after a Markdown edit: length, links, index, skill frontmatter | `.knack.json`: folders, limit, language, delivery, test command, review criteria |

The settings are described in [the `init` skill](plugins/knack/skills/init/SKILL.md). Permission to start workflows without asking is written in the project's `CLAUDE.md`: it is yours to give, not the plugin's.

## Update

Every commit on `main` is an update. To receive them automatically: `/plugin`, **Marketplaces** tab, `claude-knack`, turn auto-update on (off by default). By hand:

```bash
claude plugin marketplace update claude-knack
claude plugin update knack@claude-knack
```

A new session is then needed.

## Limits

- Cloud sessions do not load the marketplaces a project declares, so the common rules are not injected there unless the plugin is synced to the account.
- The checks report, they do not block.
- A project set up with [shipyard](https://github.com/vemore/claude-shipyard) (parallel delivery through pull requests) keeps its own method: a project follows one or the other.

## License

[MIT](LICENSE).
