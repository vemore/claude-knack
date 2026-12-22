# atelier

Un plugin [Claude Code](https://code.claude.com) qui donne à tous vos projets **la même méthode de travail légère**, et la garde à jour partout.

- **Wiki** : tout ce qui est appris est noté, daté, dans la page de son thème ; `unknown` plutôt qu'une supposition.
- **Skills** : une procédure qui resservira devient un skill ; un skill qui échoue est corrigé aussitôt.
- **Backlog** : un défaut trivial est corrigé tout de suite, les autres ont chacun leur fichier.
- **Workflows multi-agents** : le bon modèle par tâche, une revue indépendante, une escalade.
- **Fichiers courts** : 100 lignes au plus par fichier Markdown de la méthode (réglable), découpage par thème.

## Installer

```text
/plugin marketplace add vemore/claude-atelier
/plugin install atelier@claude-atelier
```

Installé pour l'utilisateur, le plugin est disponible partout et **ses hooks restent muets** dans un projet sans `.claude/atelier.json`. Il faut Python 3.9 ou plus, et git.

## Utiliser

| Commande | Rôle |
|---|---|
| `/atelier:init` | équiper un projet neuf ou presque sans documentation |
| `/atelier:migrer` | migrer un projet existant, quels que soient son `CLAUDE.md` et sa documentation |
| `/atelier:skill` | créer un skill de projet, ou améliorer celui qui a échoué |
| `/atelier:backlog` | noter un problème, trier, traiter une entrée |
| `/atelier:lancer-workflow` | lancer un workflow avec modèles, revue et escalade |
| `/atelier:remonter` | renvoyer vers ce dépôt une amélioration utile à tous les projets |

### Migrer un projet existant

1. **Inventaire** de toutes les instructions et de tous les documents.
2. **Plan** : une destination par section (`CLAUDE.md`, wiki, skill, backlog, réglage, suppression). Les dossiers existants sont adoptés plutôt que déplacés. Une règle du projet qui contredit la méthode vous est soumise.
3. **Migration** sur une branche, après votre accord, un commit par étape.
4. **Preuve** : un outil liste chaque ligne de l'ancienne documentation qui ne se retrouve plus nulle part, et un agent neuf répond à des questions sur le projet migré.
5. **Fusion** seulement après votre accord.

## Ce qui vit où

| Dans le plugin | Dans le projet |
|---|---|
| Les règles communes, injectées au début de chaque session et résumées aux sous-agents | `CLAUDE.md` court : objectif et règles propres au projet |
| Les skills de méthode | Les skills métier, le wiki, le backlog |
| Le contrôle après modification d'un fichier Markdown : longueur, liens, index, en-têtes des skills | `.claude/atelier.json` : dossiers, limite, livraison, commande de test, critères de revue |

Les réglages sont décrits dans [le skill `init`](plugins/atelier/skills/init/SKILL.md). L'autorisation de lancer des workflows sans demander s'écrit dans le `CLAUDE.md` du projet : c'est à vous de la donner, pas au plugin.

## Mettre à jour

Chaque commit de `main` est une mise à jour. Pour les recevoir automatiquement : `/plugin`, onglet **Marketplaces**, `claude-atelier`, activer l'auto-update (désactivé par défaut). À la main :

```bash
claude plugin marketplace update claude-atelier
claude plugin update atelier@claude-atelier
```

Une nouvelle session est ensuite nécessaire.

## Limites

- Les sessions cloud ne chargent pas les marketplaces déclarées par un projet : les règles communes n'y sont donc pas injectées, sauf si le plugin est synchronisé avec le compte.
- Les contrôles signalent, ils ne bloquent pas.
- Un projet équipé de [shipyard](https://github.com/vemore/claude-shipyard) (livraison par pull requests en parallèle) garde sa propre méthode : un projet suit l'une ou l'autre.

## Licence

[MIT](LICENSE).
