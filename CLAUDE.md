# claude-knack

Claude Code marketplace and plugin `knack`: a light working method shared between projects. Presentation and usage: [README.md](README.md).

## Rules

- **Public repository**: never a project, person, machine or domain name, an address, a private path or a secret, examples and commit messages included.
- The common rules have one owner: `plugins/knack/rules/method.md`. They are loaded in every session of every project: correct a rule rather than add one, and stay under 9,000 characters (tested).
- What varies between projects is a key of `.knack.json` (`DEFAULTS` in `plugins/knack/scripts/docs.py`), documented in the `init` skill and tested.
- Python 3.9, standard library. Hooks never block a tool and stay silent without `.knack.json`.
- Everything in this repository is in English. What the plugin writes in a project is in that project's language.
- No `version` field in `plugin.json`: every commit on `main` is distributed. Push to `main` only what is tested.

## Check

```bash
python3 -m unittest discover -s tests
claude plugin validate plugins/knack && claude plugin validate plugins/knack/skills && claude plugin validate .
claude --plugin-dir plugins/knack   # try it in a project
```
