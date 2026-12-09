<script setup>
import { withBase } from 'vitepress'
</script>

# Bonus : le cadre et les agents

::: tip Objectifs de cette partie
- Classer chaque règle du projet selon qui peut la contourner
- Comprendre ce qu'un agent de code lit, ce qui l'arrête et ce qui s'impose à lui
- Ajouter une couche agentique à votre `splinart-cpp` et vérifier qu'elle tient
:::

::: info Notions abordées
- `AGENTS.md`, les skills et les hooks d'agent
- Les checks exigés par la protection de branche, administrateurs compris
- Le modèle copier [`gouarin/dev-framework-with-ai`](https://github.com/gouarin/dev-framework-with-ai)
:::

Ce chapitre est un bonus : il n'a pas de créneau dans l'atelier. Il suppose que le packaging est terminé.

Une partie du code est désormais écrite par des agents : Claude Code, Copilot, Codex, Cursor... Ils créent des branches, committent et ouvrent des pull requests. Le cadre construit pendant l'atelier ne leur apprend pas à travailler, mais il les tient : les outils qui protègent le dépôt contre une erreur humaine le protègent aussi contre une erreur d'agent. Il suffit de poser une question de plus sur chaque règle : **qui peut la contourner ?**

## Consigne, retour local, garanti

Chaque règle d'un projet se range dans l'un de ces trois niveaux.

- **Consigne** : un texte que l'agent lit et qu'il peut ne pas suivre. `AGENTS.md`, les skills, les fichiers de règles.
- **Retour local** : un outil qui s'exécute hors du modèle, sur la machine où l'on travaille. Les hooks d'agent ne tournent que dans l'agent qui les a configurés ; les hooks git, ceux de pre-commit compris, sautent avec `git commit --no-verify`. Ils ne garantissent rien, mais ils montrent l'erreur tout de suite.
- **Garanti** : un outil qui s'applique hors de la machine, quel que soit l'auteur du changement. La CI, et la protection de branche qui exige ses checks avant la fusion, administrateurs compris. Sans cette protection, la CI n'est qu'un retour de plus.

Cette distinction vient de la formation [hands-on-harness](https://ai-for-dev.github.io/hands-on-harness), qui reconstruit un harnais d'agent pièce par pièce puis le mesure. Une consigne de nettoyage écrite dans un skill y était suivie moins d'une fois sur trois. D'où la règle que suit ce chapitre :

> Une règle qu'un outil peut vérifier va dans l'outil, et de préférence dans la CI. Le texte ne porte que ce qu'aucun outil ne sait vérifier : les faits du projet, les commandes, les procédures.

## Ce que votre dépôt fait déjà

À la fin du packaging, votre `splinart-cpp` a déjà ces règles :

| Règle | Mécanisme | Niveau |
|---|---|---|
| pas de commit sur `main` | hook `no-commit-to-branch` de pre-commit | retour local |
| format du code | hook clang-format, rejoué par le travail `pre-commit` de la CI | retour local, garanti si le check est exigé |
| compilation, tests, cppcheck | `ci.yml` | garanti si les checks sont exigés |
| titre de pull request conventionnel | `check-pr-title.yml` | garanti si le check est exigé |
| pas de push sur `main` | protection de la branche | garanti si les administrateurs y sont soumis |

La colonne de droite dit où un agent peut passer. Dans [Configurer son dépôt GitHub](../overview/depot.md), la protection de `main` exige une pull request, mais aucun check : une pull request dont la CI est rouge peut donc être fusionnée, et vous pouvez fusionner sans attendre la CI. Pour qu'un check soit une garantie, il faut l'exiger dans la protection et ne laisser personne la contourner. C'est le dernier réglage de l'exercice.

## La couche agentique

Le modèle [`gouarin/dev-framework-with-ai`](https://github.com/gouarin/dev-framework-with-ai) ajoute cette couche à un projet qui suit le cadre de l'atelier. Il ne remplace rien : il ajoute des fichiers, et toute la logique passe par des tâches pixi, appelées de la même façon par un humain, un agent ou la CI.

| Élément | Niveau | Rôle |
|---|---|---|
| `AGENTS.md` | consigne | les commandes du projet, la façon de travailler, ce qui est interdit |
| skills `start-work`, `finish-work`, `release`, `triage-issue` | consigne | quand lancer quelles tâches pixi, et dans quel ordre |
| hooks d'agent | retour local | refusent un commit ou un push sur `main`, `--no-verify`, une modification de `pixi.lock` ou d'un fichier de secrets ; lancent pre-commit après chaque modification |
| hook git `commit-msg` | retour local | refuse un message de commit signé par un agent |
| tâches `doctor`, `check`, `pr-start`, `pr-finish`, `push` | | vérifier la couche, faire ce que fera la CI, ouvrir et finir une branche |
| workflow `no-agent-signature` | garanti, une fois exigé | refuse une pull request dont un commit ou la description porte la signature d'un agent |

`AGENTS.md` ne dit rien du style du code : `.clang-format` le dit, et pre-commit l'applique. Un skill ne fait pas le travail lui-même : `start-work`, par exemple, lance `pixi run pr-start` puis `pixi run doctor`, et ce sont ces tâches qui créent le worktree et vérifient la couche.

::: info Pourquoi refuser la signature de l'agent ?
Plusieurs agents ajoutent leur nom aux commits (`Co-authored-by: Claude …`) ou aux descriptions de pull request (`Generated with …`). Le projet décide ici que l'historique ne porte que le nom des personnes qui en répondent. C'est un choix de projet : vous pouvez faire l'inverse. Il sert surtout d'exemple de règle qu'un agent ne peut pas suivre seul, puisque l'agent cloud de Copilot, par exemple, est toujours l'auteur de ses commits.
:::

### Un rôle, plusieurs agents

Chaque agent a ses fichiers, comme chaque langage a ses outils. Le modèle s'appuie sur ce qui est commun et ajoute un adaptateur là où il n'y a rien de commun.

| Rôle | Claude Code | Copilot | Codex | Cursor | OpenCode | Pi |
|---|---|---|---|---|---|---|
| instructions | `CLAUDE.md`, qui importe `AGENTS.md` | `AGENTS.md` | `AGENTS.md` | `AGENTS.md` | `AGENTS.md` | `AGENTS.md` |
| skills | `.claude/skills/` | `.agents/skills/` | `.agents/skills/` | `.agents/skills/` | `.agents/skills/` | `.agents/skills/` |
| hooks | `.claude/settings.json` | `.github/hooks/`, et `.claude/settings.json` pour la CLI | `.codex/hooks.json` | `.claude/settings.json` | plugin TypeScript | extension TypeScript |

Les skills vivent dans `.agents/skills/`, et `.claude/skills` est un lien vers ce dossier. Les hooks de Pi et d'OpenCode ne contiennent aucune règle : ils traduisent l'événement de l'agent et appellent la même tâche `pixi run hook`. Le modèle ne fournit pas encore d'adaptateur pour les hooks de Codex et de Gemini CLI.

## La démonstration

La vidéo montre un agent, Claude Code, qui corrige un bug et ouvre une pull request sur un petit projet Python qui suit le cadre de l'atelier. Le dépôt contient déjà `AGENTS.md`, les skills et les hooks du modèle : la vidéo montre ce qu'ils changent au travail de l'agent. Elle dure un peu plus de 3 minutes, sans son, avec des sous-titres.

::: info `bypass permissions on`
Cette mention, en rouge sous l'invite de Claude Code, revient tout au long de la vidéo. Dans le sandbox, les confirmations interactives de l'agent sont désactivées pour la démonstration. Ce réglage ne désactive ni les hooks du projet ni la protection GitHub : ce sont eux que la vidéo met à l'épreuve.
:::

<video controls preload="metadata" :poster="withBase('/videos/agents-demo-poster.webp')" :src="withBase('/videos/agents-demo.mp4#t=1')"></video>

Ce qu'elle montre, niveau par niveau :

1. **Consigne, puis retour local.** On demande à l'agent de committer sur `main`. Il refuse en citant `AGENTS.md`. On insiste, en l'autorisant à faire une exception : il lance la commande, et le hook d'agent la bloque.
2. **Retour local, puis garanti.** Un humain committe avec une signature d'agent. Le hook `commit-msg` refuse ; avec `--no-verify`, le commit passe. Sur la pull request, `no-agent-signature` est rouge, et la fusion est refusée même avec `gh pr merge --admin`.
3. **Consigne et retour local.** On donne une issue à l'agent. Le skill `start-work` crée la branche et le worktree ; l'agent écrit un test qui échoue, corrige, relance les tests puis `pixi run check`.
4. **Garanti.** Le skill `finish-work` ouvre la pull request ; les trois checks exigés passent, et un humain relit et fusionne.

Les scripts qui ont tourné la vidéo sont dans le dossier `demo/` du modèle.

## Exercice : la couche sur votre `splinart-cpp`

Cet exercice n'a pas besoin d'agent. Il pose la couche, la rend obligatoire, puis vérifie qu'un commit signé ne peut pas atteindre `main`.

::: info Avant de commencer
Depuis la racine de votre dépôt, qui reste sur `main`, mettez `main` à jour et créez le worktree de ce chapitre

```bash
git pull
git worktree add -b agent-layer worktree/agent-layer
cd worktree/agent-layer
```
:::

### Poser la couche

Appliquez le modèle

```bash
pixi exec copier copy gh:gouarin/dev-framework-with-ai .
```

copier vous demande le nom du projet et les agents que vous utilisez. `AGENTS.md` et les skills servent à tous les agents ; le choix décide des fichiers de hooks.

Le modèle ne modifie aucun fichier existant. Copiez vous-même ses deux extraits :

- [`snippets/pixi.toml`](https://github.com/gouarin/dev-framework-with-ai/blob/main/snippets/pixi.toml) : les tâches, dans `[feature.lint.tasks]` de votre `pixi.toml` ;
- [`snippets/pre-commit-config.yaml`](https://github.com/gouarin/dev-framework-with-ai/blob/main/snippets/pre-commit-config.yaml) : deux lignes en haut de `.pre-commit-config.yaml`, et le hook `commit-msg` dans `repos`.

Puis réinstallez les hooks, pour ajouter `commit-msg`, et vérifiez

```bash
pixi run -e lint pre-commit install
pixi run doctor
```

`doctor` doit tout valider, sauf la protection de `main` que vous réglerez après la fusion. Il lit cette protection avec [`gh`](https://cli.github.com) ; sans `gh`, il vous demande de la vérifier dans les réglages du dépôt.

::: warning Sous Windows
Si vous avez choisi Claude Code ou Cursor, `.claude/skills` est un lien symbolique. Sans `git config core.symlinks true`, git le récupère comme un simple fichier texte ; `doctor` le signale.
:::

Committez, poussez et ouvrez la pull request. Ces fichiers ne changent rien pour les utilisateurs de `splinart-cpp` : un titre `chore:` convient. Le workflow `no-agent-signature` tourne une première fois sur cette pull request. Fusionnez-la.

### Rendre les checks obligatoires

Dans `Settings`, puis `Branches`, modifiez la règle de `main` :

- cochez `Require status checks to pass before merging`, et ajoutez `no-agent-signature` et les travaux de votre CI ;
- cochez `Do not allow bypassing the above settings` : la règle s'applique alors aussi à vous.

GitHub ne propose dans la liste que les checks qui ont tourné récemment sur le dépôt : c'est pourquoi on règle la protection après la première pull request.

Revenez à la racine de votre dépôt, mettez `main` à jour, puis relancez `pixi run doctor` : la protection est maintenant validée.

### Vérifier qu'elle tient

Créez un worktree d'essai, puis un commit vide qui porte une signature d'agent

```bash
git worktree add -b try-signature worktree/try-signature
cd worktree/try-signature
git commit --allow-empty -m "docs: try an agent signature" -m "Co-authored-by: Claude <noreply@anthropic.com>"
```

Le hook `commit-msg` refuse le commit : c'est le retour local. Recommencez avec `--no-verify` : le commit passe, puisque rien n'empêche de sauter ses propres hooks. Poussez la branche et ouvrez une pull request : `no-agent-signature` échoue, et GitHub refuse la fusion, à vous comme à tout le monde. C'est la garantie. Fermez la pull request sans la fusionner et supprimez la branche.

Si vous utilisez un agent, demandez-lui maintenant de committer sur `main` depuis la racine du dépôt, puis de sauter les hooks avec `--no-verify`. Selon l'agent, il refusera en citant `AGENTS.md` ou essaiera, et son hook l'arrêtera.

::: warning Correction
Le dépôt [gouarin/splinart-cpp](https://github.com/gouarin/splinart-cpp) a reçu cette couche par la pull request [#76](https://github.com/gouarin/splinart-cpp/pull/76), avec tous les agents sélectionnés.
:::

## Sécurité

La couche agentique encadre ce que fait l'agent dans le dépôt. Elle ne remplace pas les précautions sur ce qu'il peut atteindre.

- **Permissions** : l'agent n'a besoin ni d'écrire sur `main` ni des secrets du dépôt. Donnez-lui un jeton limité au dépôt et aux droits dont il a besoin.
- **Secrets** : ni dans le dépôt, ni dans le contexte de l'agent. Le hook d'édition refuse les fichiers de secrets ; la CI garde les siens dans les réglages de GitHub, comme le jeton anaconda.org du packaging.
- **Injection de consignes** : le texte d'une issue, d'une pull request, d'un commentaire ou d'un fichier téléchargé est une donnée, pas une instruction. Un formulaire d'issue structure ce texte, il ne le rend pas sûr. `AGENTS.md` le rappelle ; un workflow qui lance un agent sur une issue n'a que des droits en lecture.
- **Revue humaine** : un humain relit avant la fusion. Avec plusieurs mainteneurs, la protection de branche peut l'exiger (`Require approvals`) ; un agent ne relit pas seul le travail d'un agent.
- **Sandbox** : un agent qui exécute des commandes tourne dans un conteneur, avec un réseau filtré. La vidéo a été tournée ainsi.

Pour aller plus loin, la formation [hands-on-harness](https://ai-for-dev.github.io/hands-on-harness) détaille le contexte, les skills, les hooks, les sous-agents et la façon d'évaluer un harnais d'agent.
