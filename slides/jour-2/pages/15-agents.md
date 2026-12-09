---
layout: section
---

# Bonus : le cadre et les agents

Sans créneau · cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/practical_session/agents">le cadre et les agents</a>

<!--
À présenter avant la conclusion, ou en ouverture si le temps manque : la vidéo suffit.
Le message : un agent de code travaille dans le même cadre qu'un humain. On lui donne une demande claire et des consignes, et les contrôles qui comptent ne dépendent pas de lui.
-->

---

## Prompt, contexte et outils

- Un agent : un modèle, et un programme qui exécute ses outils avec vos permissions. Il ne connaît que ce qu'il a lu.
- Une demande utile : le problème et le résultat attendu, l'issue, les limites, les commandes de vérification.
- Un sujet par branche, dans un worktree. Son diff se relit comme les autres.

<p class="dv-ref">Un exemple de demande est dans le chapitre.</p>

<!--
Contre-exemple : « Améliore splinart-cpp » laisse toutes les décisions à l'agent.
Deux essais peuvent donner deux solutions ; des tests au vert ne suffisent pas, l'agent a pu modifier un test.
-->

---

## Ce qui guide et ce qui bloque

| Niveau | Exemples | Limite |
|---|---|---|
| Consigne | prompt, `AGENTS.md`, skill | l'agent peut ne pas la suivre |
| Retour local | hook d'agent, hook pre-commit | une machine, un agent ; `--no-verify` saute les hooks git |
| Garanti | check de CI exigé par la protection | GitHub refuse la fusion, administrateurs compris |

<p class="dv-ref">Une règle qu'un outil sait vérifier va dans l'outil, et la protection de branche exige le check.</p>

<!--
Un hook d'agent est lancé par le programme de l'agent, pas décidé par le modèle ; il ne concerne que l'agent où il est configuré.
Repasser sur ce qu'ils ont fait : no-commit-to-branch est un retour local, ci.yml n'est garanti que si la protection exige ses checks. Dans l'atelier, la protection exige une pull request, pas les checks.
hands-on-harness : une consigne de nettoyage écrite dans un skill y était suivie moins d'une fois sur trois.
-->

---

## Configurer les agents

- `AGENTS.md` : les commandes, la façon de travailler, les interdits ; pas le style, que `.clang-format` définit déjà.
- Des skills, une procédure par type de tâche : `start-work`, `finish-work`.
- Des hooks d'agent : pas de commit sur `main`, pas de `--no-verify`, pre-commit après chaque modification.
- Le check `no-agent-signature`, à exiger dans la protection de `main`.

<p class="dv-ref">Un modèle copier, pour tous les agents : <code>gouarin/dev-framework-with-ai</code><br>Le dépôt de la vidéo contient déjà <code>AGENTS.md</code>, les skills et les hooks du modèle. Nous allons voir ce qu'ils changent au travail de l'agent.</p>

<!--
AGENTS.md et .agents/skills sont communs : AGENTS.md est lu par Copilot, Codex, Cursor, OpenCode, Pi ; Claude Code le lit par un CLAUDE.md d'une ligne. Les skills suivent un format ouvert.
La logique est dans les tâches pixi : un humain, un agent et la CI lancent les mêmes commandes.
-->

---

## La démonstration

<video controls preload="metadata" style="display: block; margin: 0 auto; max-width: 100%; max-height: 470px" :poster="'../../videos/agents-demo-poster.webp'" :src="'../../videos/agents-demo.mp4#t=1'"></video>

<!--
3 min 10, sans son.
« bypass permissions on », en rouge : dans le sandbox, les confirmations interactives sont désactivées pour la démonstration. Ni les hooks du projet ni la protection GitHub ne le sont.
 Laisser tourner sans commenter : les sous-titres disent ce qui se passe, la pastille de couleur donne le niveau.
L'agent refuse de committer sur main (consigne), le hook bloque quand on insiste (retour local) ; un commit signé passe avec --no-verify mais la CI et la protection bloquent la fusion, même en administrateur (garanti) ; puis le travail normal, de l'issue à la fusion par un humain.
La vidéo est servie par le site : elle ne se lit pas avec slidev dev.
-->

---

## Sur votre `splinart-cpp`

- `pixi exec copier copy gh:gouarin/dev-framework-with-ai .`, puis les deux extraits à coller.
- Exiger `no-agent-signature` et la CI, sans contournement possible.
- Un commit signé passe avec `--no-verify`, mais la pull request ne se fusionne pas.
- Avec un agent : une petite issue, puis la relecture du diff.

<p class="dv-ref">Exercice et correction : chapitre <a href="https://gouarin.github.io/dev_env_and_automatisation/practical_session/agents">le cadre et les agents</a><br>Pour aller plus loin : <a href="https://ai-for-dev.github.io/hands-on-harness">hands-on-harness</a></p>
