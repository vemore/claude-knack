# claude-atelier

Marketplace et plugin Claude Code `atelier` : une méthode de travail légère, partagée entre projets. Présentation et usage : [README.md](README.md).

## Règles

- **Dépôt public** : jamais de nom de projet, de personne, de machine ou de domaine, d'adresse, de chemin privé ni de secret, y compris dans les exemples et les messages de commit.
- Les règles communes ont un seul propriétaire : `plugins/atelier/rules/method.md`. Elles sont chargées dans chaque session de chaque projet : corriger une règle plutôt qu'en ajouter une, et rester sous 9 000 caractères (testé).
- Ce qui varie d'un projet à l'autre est une clé de `.claude/atelier.json` (`DEFAULTS` dans `plugins/atelier/scripts/docs.py`), documentée dans le skill `init` et testée.
- Python 3.9, bibliothèque standard. Les hooks ne bloquent jamais un outil et restent muets sans `.claude/atelier.json`.
- Le contenu du plugin est en anglais ; il écrit la documentation des projets dans leur langue. README et ce fichier sont en français.
- Pas de champ `version` dans `plugin.json` : chaque commit de `main` est distribué. Ne pousser sur `main` que ce qui est testé.

## Vérifier

```bash
python3 -m unittest discover -s tests
claude plugin validate plugins/atelier && claude plugin validate plugins/atelier/skills && claude plugin validate .
claude --plugin-dir plugins/atelier   # essai dans un projet
```
