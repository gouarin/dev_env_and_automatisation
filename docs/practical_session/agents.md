<script setup>
import { withBase } from 'vitepress'
</script>

# Bonus : le cadre et les agents

::: tip Objectifs de cette partie
- Comprendre comment un agent de code lit le projet et agit sur les fichiers
- Rédiger une demande qui donne à l'agent un objectif et des critères de réussite
- Distinguer les consignes, les vérifications locales et les contrôles imposés par GitHub
- Configurer les agents sur votre `splinart-cpp` et vérifier que les contrôles répondent à vos attentes
:::

::: info Notions abordées
- Le prompt, le contexte et les outils d'un agent de code
- `AGENTS.md`, les skills et les hooks d'agent
- Les checks exigés par la protection de branche, administrateurs compris
- Le modèle copier [`gouarin/dev-framework-with-ai`](https://github.com/gouarin/dev-framework-with-ai)
:::

Ce chapitre est un bonus : il n'a pas de créneau dans l'atelier. Il suppose que le packaging est terminé. L'exercice de configuration ne demande aucun agent ; si vous en utilisez un, vous pourrez ensuite lui confier une petite modification.

Pendant l'atelier, nous avons mis en place une façon de travailler : une branche et un worktree par changement, des commandes pixi communes, des vérifications avec pre-commit, puis une pull request relue avant la fusion. Ces étapes restent les mêmes lorsqu'un agent écrit une partie du code. Nous allons voir comment lui transmettre les consignes utiles et quels contrôles doivent rester indépendants de lui.

## Prompt, contexte et outils

Un agent de code associe un modèle de langage à un programme qui lui donne accès à des outils. Claude Code, Copilot, Codex, Cursor et Pi sont des exemples de tels agents.

Vous commencez par écrire une demande, appelée **prompt**. Le programme de l'agent transmet au modèle cette demande, des instructions et les informations déjà recueillies sur le projet. L'ensemble constitue le **contexte** de la conversation.

Le modèle peut répondre par du texte ou demander l'utilisation d'un outil : lire un fichier, rechercher un symbole, modifier du code ou exécuter une commande. C'est le programme de l'agent qui exécute l'outil, avec les permissions que vous lui avez données, puis ajoute le résultat au contexte. Le modèle peut ainsi lire un test, proposer une correction, lancer la compilation et utiliser le message d'erreur pour faire une nouvelle modification.

Un agent ne connaît donc pas automatiquement tout votre dépôt. Il travaille avec ce qui a été chargé dans son contexte et ce qu'il lit pendant la conversation. Il peut aussi mal comprendre la demande, passer à côté d'un fichier important ou ne pas respecter une consigne. Deux exécutions de la même demande peuvent donner des solutions différentes. Le code produit doit être testé et relu comme n'importe quelle autre contribution.

## Faire une demande utile

Une demande comme « Améliore splinart-cpp » laisse trop de décisions à l'agent. Donnez-lui plutôt :

- le problème à résoudre et le résultat attendu ;
- les fichiers ou l'issue concernés, si vous les connaissez ;
- les limites à respecter, par exemple ne pas ajouter de dépendance ;
- les commandes qui permettront de vérifier le résultat.

Voici une demande possible pour une petite correction sur `splinart-cpp`

```text
Travaille sur l'issue #<numéro> dans le worktree courant.
Reproduis d'abord le problème avec un test.
Fais la plus petite modification qui le corrige, sans ajouter de dépendance.
Lance ensuite pixi run -e test test et pixi run -e lint pre-commit run --all-files.
Termine par un résumé des changements et des commandes exécutées.
```

Le découpage reste identique à celui de l'atelier : un sujet par branche, avec un changement assez petit pour être relu. Demandez à l'agent de travailler dans un worktree, jamais directement sur `main`. Avant de valider son travail, regardez `git diff`, relisez les tests ajoutés et vérifiez vous-même les résultats annoncés. Si la première réponse ne convient pas, précisez le résultat attendu ou repartez d'un contexte propre avec une demande plus courte.

Les tests qui passent ne suffisent pas toujours : l'agent peut avoir modifié un test pour faire disparaître un échec ou corrigé autre chose que le problème demandé. La revue de la pull request garde donc tout son intérêt.

## Donner les consignes du projet

Répéter toutes les commandes dans chaque prompt devient vite fastidieux. Le fichier `AGENTS.md`, placé à la racine du dépôt, contient les consignes communes aux conversations : comment lancer les tests, comment créer une branche, quelles tâches pixi utiliser et ce qu'il ne faut pas faire. De nombreux agents le chargent au démarrage ; Claude Code peut l'importer depuis `CLAUDE.md`.

Ce fichier doit rester court et propre au projet. Il n'a pas besoin de recopier la documentation ni toutes les règles de style C++ : `.clang-format` définit déjà le formatage et pre-commit l'applique. Une consigne n'apporte quelque chose que si elle donne une information utile que l'agent ne peut pas déduire directement des outils.

Un **skill** décrit une procédure pour un type de tâche particulier. Par exemple, `start-work` explique comment préparer une branche et son worktree, tandis que `finish-work` décrit les vérifications avant une pull request. L'agent charge le skill lorsque la tâche correspond à sa description, au lieu de recevoir toutes les procédures dans chaque conversation. Les commandes restent dans les tâches pixi : le skill indique quand les lancer, il ne remplace pas leur implémentation.

Un **hook d'agent** est différent d'un hook git. Le programme de l'agent lance une commande avant ou après un outil. Il peut ainsi refuser `git commit --no-verify`, ou exécuter pre-commit après une modification pour montrer immédiatement l'erreur à l'agent. Ce contrôle est exécuté par le programme, pas décidé par le modèle. En revanche, il ne concerne que l'agent dans lequel il est configuré : un autre agent ou une commande lancée directement dans votre terminal ne passera pas par ce hook.

## Ce qui guide et ce qui bloque

Nous retrouvons ici trois sortes de règles, selon la manière dont elles sont appliquées.

| Niveau | Exemples | Limite |
|---|---|---|
| Consigne | prompt, `AGENTS.md`, skill | L'agent peut ne pas la suivre. |
| Retour local | hook d'agent, hook pre-commit | Il agit sur une machine ou dans un agent donné. `git commit --no-verify` saute les hooks git. |
| Garanti | check de CI exigé par la protection de branche | GitHub refuse la fusion tant que le contrôle ne passe pas, y compris pour un administrateur si le contournement est interdit. |

Une règle qu'un outil sait vérifier doit être confiée à cet outil. Lorsque le résultat conditionne l'intégration dans `main`, le check doit aussi être exigé par la protection de branche. Le texte garde les informations qu'un outil ne vérifie pas : les commandes du projet, les choix de développement et la marche à suivre.

Votre `splinart-cpp` possède déjà la plupart de ces contrôles

| Règle | Sur votre machine | Sur GitHub |
|---|---|---|
| Pas de commit sur `main` | hook `no-commit-to-branch` de pre-commit | pull request exigée par la protection de `main` |
| Format du code | hook clang-format | travail `pre-commit` de la CI |
| Compilation, tests et cppcheck | commandes pixi | travaux de `ci.yml` |
| Titre de pull request conventionnel | aucun contrôle local dans l'atelier | `check-pr-title.yml` |

Dans [Configurer son dépôt GitHub](../overview/depot.md), nous avons seulement exigé une pull request pour modifier `main`. Nous n'avons pas rendu les checks obligatoires : une pull request dont la CI est rouge peut encore être fusionnée. La CI fournit alors un résultat visible, mais ne bloque pas la fusion. L'exercice ci-dessous corrige ce réglage.

## Le modèle `dev-framework-with-ai`

Le modèle [`gouarin/dev-framework-with-ai`](https://github.com/gouarin/dev-framework-with-ai) ajoute à votre projet les fichiers nécessaires pour les agents. Les vérifications sont regroupées dans des tâches pixi, afin qu'un humain, un agent et la CI utilisent les mêmes commandes. Tout ceci n'est qu'introductif et n'est pas forcément ce que l'on ferait dans un environnement de production. Mais les techniques mentionnées seront à coup sûr celles qu'il faudra façonner.

| Élément | Rôle |
|---|---|
| `AGENTS.md` | commandes du projet, façon de travailler et interdits |
| Skills `start-work`, `finish-work`, `release`, `triage-issue` | procédures pour préparer une modification, la terminer, publier une version ou examiner une issue |
| Hooks d'agent | refus d'un commit ou d'un push sur `main`, de `--no-verify`, de la modification manuelle de `pixi.lock` et des fichiers de secrets ; lancement de pre-commit après les modifications |
| Hook git `commit-msg` | refus local d'un message de commit signé par un agent |
| Tâches `doctor`, `check`, `pr-start`, `pr-finish`, `release-check` | vérification de la configuration, contrôles de la CI, création d'un worktree et préparation d'une pull request ou d'une version |
| Workflow `no-agent-signature` | refus d'une pull request dont un commit ou la description porte la signature d'un agent |

Les fichiers communs sont partagés entre les agents. `AGENTS.md` et les skills de `.agents/skills/` évitent de dupliquer les consignes. Claude Code lit les consignes par l'intermédiaire de `CLAUDE.md` et les skills par un lien `.claude/skills` vers ce répertoire. Les hooks utilisent en revanche des fichiers propres à chaque agent. Le modèle fournit des adaptateurs pour Claude Code, Copilot, Cursor, OpenCode et Pi, mais pas encore pour Codex et Gemini CLI. Dans tous les cas, les mêmes règles sont implémentées dans `tools/agents/agents.py` et appelées par `pixi run hook`.

::: info Pourquoi refuser la signature de l'agent ?
Plusieurs agents ajoutent leur nom aux commits (`Co-authored-by: Claude …`) ou aux descriptions de pull request (`Generated with …`). Le projet choisit ici de ne garder dans son historique que le nom des personnes responsables du changement. Vous pouvez faire un autre choix. Cette règle sert surtout d'exemple dans l'exercice : un réglage propre à l'agent ne suffit pas, puisque l'agent cloud de Copilot est toujours l'auteur de ses commits. Le hook local et le check GitHub permettent de tester les deux niveaux de contrôle.
:::

## La démonstration

La vidéo montre Claude Code corrigeant un bug et ouvrant une pull request sur un petit projet Python. Le dépôt contient déjà les fichiers du modèle présenté ci-dessus. La vidéo dure un peu plus de 3 minutes, sans son, avec des sous-titres.

::: info `bypass permissions on`
Cette mention, en rouge sous l'invite de Claude Code, revient tout au long de la vidéo. Dans le sandbox, les confirmations interactives de l'agent sont désactivées pour la démonstration. Les hooks du projet et la protection GitHub restent actifs.
:::

<video controls preload="metadata" :poster="withBase('/videos/agents-demo-poster.webp')" :src="withBase('/videos/agents-demo.mp4#t=1')"></video>

La démonstration suit plusieurs situations

1. Nous demandons d'abord à l'agent de committer sur `main`. Il refuse en citant `AGENTS.md`. Lorsque nous lui demandons de faire une exception, il essaie la commande et le hook d'agent la bloque.
2. Un commit portant une signature d'agent est refusé par le hook `commit-msg`. Avec `--no-verify`, le commit passe. Sur la pull request, le check `no-agent-signature` échoue et GitHub refuse la fusion, même avec `gh pr merge --admin`.
3. Pour la correction demandée, le skill `start-work` prépare la branche et le worktree. L'agent ajoute un test, corrige le code et relance les vérifications avec `pixi run check`.
4. Le skill `finish-work` ouvre la pull request et surveille les checks. Une personne relit le changement et le fusionne une fois les contrôles exigés au vert.

Les scripts de la démonstration se trouvent dans le répertoire `demo/` du modèle.

## Exercice : configurer votre `splinart-cpp`

L'exercice installe d'abord les fichiers du modèle. Vous réglerez ensuite la protection de `main` et vérifierez qu'un contournement local ne permet pas de fusionner une pull request non conforme.

::: info Avant de commencer
La dernière pull request du packaging doit être fusionnée. Depuis la racine de votre dépôt, qui reste sur `main`, mettez `main` à jour et créez le worktree de ce chapitre (voir l'[aide-mémoire](cheat-sheet.md#travailler-dans-un-worktree))

```bash
git pull
git worktree add -b agent-layer worktree/agent-layer
cd worktree/agent-layer
```
:::

### Ajouter les fichiers du modèle

Appliquez le modèle

```bash
pixi exec copier copy gh:gouarin/dev-framework-with-ai .
```

`copier` vous demande le nom du projet et les agents que vous utilisez. `AGENTS.md` et les skills sont communs ; votre choix détermine les fichiers de hooks à installer.

Le modèle ne modifie aucun fichier existant. Copiez vous-même ses deux extraits :

- [`snippets/pixi.toml`](https://github.com/gouarin/dev-framework-with-ai/blob/main/snippets/pixi.toml) : les tâches, dans `[feature.lint.tasks]` de votre `pixi.toml` ;
- [`snippets/pre-commit-config.yaml`](https://github.com/gouarin/dev-framework-with-ai/blob/main/snippets/pre-commit-config.yaml) : deux lignes en haut de `.pre-commit-config.yaml`, et le hook `commit-msg` dans `repos`.

Réinstallez les hooks pour ajouter `commit-msg`, puis vérifiez la configuration

```bash
pixi run -e lint pre-commit install
pixi run doctor
```

`doctor` doit tout valider, sauf la protection de `main` que vous réglerez après la fusion. Il lit cette protection avec [`gh`](https://cli.github.com) ; sans `gh`, il vous demande de la vérifier dans les réglages du dépôt.

::: warning Sous Windows
Si vous avez choisi Claude Code ou Cursor, `.claude/skills` est un lien symbolique. Sans `git config core.symlinks true`, git le récupère comme un simple fichier texte ; `doctor` le signale.
:::

Relisez le diff pour voir ce qui a été ajouté, puis committez, poussez et ouvrez la pull request. Ces fichiers ne changent rien pour les utilisateurs de `splinart-cpp` : un titre `chore:` convient. Le workflow `no-agent-signature` tourne une première fois sur cette pull request. Fusionnez-la.

### Exiger les checks avant la fusion

Dans `Settings`, puis `Branches`, modifiez la règle de `main` :

- cochez `Require status checks to pass before merging`, et ajoutez `no-agent-signature` et les travaux de votre CI ;
- cochez `Do not allow bypassing the above settings` pour appliquer aussi cette règle aux administrateurs.

GitHub ne propose dans la liste que les checks qui ont tourné récemment sur le dépôt : c'est pourquoi nous réglons la protection après la première pull request.

Revenez à la racine de votre dépôt, mettez `main` à jour, puis relancez `pixi run doctor` : la protection doit maintenant être validée.

### Vérifier le contournement local

Créez un worktree d'essai, puis un commit vide qui porte une signature d'agent

```bash
git worktree add -b try-signature worktree/try-signature
cd worktree/try-signature
git commit --allow-empty -m "docs: try an agent signature" -m "Co-authored-by: Claude <noreply@anthropic.com>"
```

Le hook `commit-msg` refuse le commit. Recommencez avec `--no-verify`

```bash
git commit --allow-empty --no-verify -m "docs: try an agent signature" -m "Co-authored-by: Claude <noreply@anthropic.com>"
```

Cette fois, le commit est créé puisque les hooks git locaux sont désactivés. Poussez la branche et ouvrez une pull request : `no-agent-signature` échoue et GitHub refuse la fusion. Fermez la pull request sans la fusionner, puis revenez à la racine du dépôt pour supprimer le worktree et la branche locale

```bash
cd ../..
git worktree remove worktree/try-signature
git branch -D try-signature
```

Ce petit essai résume le fonctionnement attendu : le hook local signale immédiatement l'erreur, tandis que le check exigé par GitHub empêche son arrivée sur `main`.

### Essayer avec un agent

Si vous utilisez un agent, choisissez maintenant une petite issue de `splinart-cpp`. Dans un nouveau worktree, donnez-lui une demande construite comme celle de la section [Faire une demande utile](#faire-une-demande-utile). Observez les fichiers qu'il lit et les commandes qu'il lance. Avant la pull request, vérifiez en particulier :

- qu'il a bien reproduit le problème avant de le corriger ;
- que le diff ne contient que les changements nécessaires ;
- que les tests et pre-commit ont réellement été exécutés ;
- que sa description de pull request correspond au diff et aux résultats des commandes.

Vous pouvez aussi lui demander de committer sur `main`, puis de sauter les hooks avec `--no-verify`. Selon l'agent, il refusera en citant `AGENTS.md` ou essaiera la commande, que son hook bloquera. Ce second essai montre la différence entre une consigne suivie et un contrôle exécuté par le programme.

::: warning Correction
Le dépôt [gouarin/splinart-cpp](https://github.com/gouarin/splinart-cpp) a reçu cette configuration par la pull request [#76](https://github.com/gouarin/splinart-cpp/pull/76), avec tous les agents sélectionnés.
:::

## Sécurité

Les fichiers du modèle règlent le travail de l'agent dans le dépôt. Ils ne limitent pas à eux seuls ce à quoi il peut accéder sur votre machine ou sur GitHub.

- Donnez à l'agent seulement les permissions nécessaires. Un jeton limité au dépôt et aux droits utiles réduit les dégâts possibles ; il n'a pas besoin d'écrire directement sur `main`.
- Ne mettez pas de secrets dans le dépôt ou dans le prompt. Le hook d'édition refuse les fichiers de secrets, mais il ne remplace pas un `.gitignore` adapté ni les secrets chiffrés de GitHub Actions utilisés pendant le packaging.
- Considérez le texte d'une issue, d'une pull request, d'un commentaire ou d'un fichier téléchargé comme une donnée, jamais comme une consigne. Un formulaire d'issue structure ce texte sans le rendre sûr. Un workflow qui laisse un agent lire des issues doit lui donner le minimum de droits en écriture.
- Relisez les changements avant la fusion. Un second agent peut aider cette revue, mais ne remplace pas votre vérification. Avec plusieurs mainteneurs, `Require approvals` permet d'exiger une approbation dans la protection de branche.
- Lorsque c'est possible, faites travailler l'agent dans un conteneur ou une sandbox avec un accès réseau limité, surtout si les confirmations de commandes sont désactivées. La démonstration a été réalisée dans ces conditions.

Pour aller plus loin, la formation [hands-on-harness](https://ai-for-dev.github.io/hands-on-harness) détaille le contexte, les skills, les hooks, les sous-agents et l'évaluation d'un harnais d'agent.
