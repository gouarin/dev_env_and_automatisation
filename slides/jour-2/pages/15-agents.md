---
layout: section
---

# Bonus : le cadre et les agents

Sans créneau · cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/practical_session/agents">le cadre et les agents</a>

<!--
À présenter avant la conclusion, ou en ouverture si le temps manque : la vidéo suffit.
Fil de la présentation : comment formuler une demande, ce que fait l'agent avec cette demande, puis comment conserver les contrôles mis en place pendant l'atelier.
Le chapitre donne une base de travail, pas une configuration de production prête à l'emploi. Les règles choisies, notamment le refus des signatures d'agent, sont à adapter au projet.
-->

---

## Comment un agent travaille-t-il ?

- Le modèle propose une réponse ou une action.
- Le programme de l'agent peut alors lire un fichier, modifier le code ou lancer une commande, avec vos permissions.
- Le résultat est ajouté au contexte avant l'étape suivante.

<p class="dv-ref">Le contexte contient votre demande, les consignes, les fichiers lus et les résultats des commandes. Il ne contient pas forcément tout le dépôt.</p>

<!--
Un agent associe un modèle de langage et un programme qui sait lire ou modifier un fichier, rechercher du code et lancer une commande. Le modèle ne lance pas la commande lui-même : c'est le programme qui le fait.
Donner un exemple : l'agent lit un test, propose une correction, lance pixi, puis utilise l'erreur affichée pour modifier sa proposition.
Le résultat dépend donc de ce que l'agent a dans son contexte. Il peut mal comprendre ou passer à côté d'un fichier. Deux exécutions de la même demande peuvent aussi donner deux solutions différentes.
-->

---

## Une demande utile

```text
Travaille sur l'issue #<numéro>, dans ce worktree.
Ajoute un test qui reproduit le problème.
Corrige le problème sans nouvelle dépendance.
Lance pixi run -e test test et pixi run -e lint pre-commit run --all-files.
Résume tes changements et les résultats des commandes.
```

<p class="dv-ref">Une branche et un worktree par sujet. Vous relisez le diff avant la pull request.</p>

<!--
Faire lire ces quelques lignes. On reconnaît les commandes déjà utilisées dans l'atelier.
Le contre-exemple est « Améliore splinart-cpp » : l'agent doit choisir lui-même le problème, l'étendue et les critères de réussite.
Demander la plus petite modification limite le diff à relire. Le test d'abord permet de vérifier que l'agent a compris le problème.
Un test au vert ne suffit pas : l'agent a pu modifier le test ou corriger autre chose. Relire le code et la description de la pull request.
-->

---

## Qui peut contourner la règle ?

- **Consigne** : le prompt, `AGENTS.md` et les skills orientent le travail, mais l'agent peut ne pas les suivre.
- **Retour local** : un hook signale l'erreur tout de suite. `--no-verify` saute les hooks git.
- **Garanti** : un check exigé par GitHub empêche la fusion, administrateurs compris si le contournement est interdit.

<p class="dv-ref">Dans votre dépôt, la pull request est obligatoire. Les checks de la CI ne le sont pas encore.</p>

<!--
Reprendre no-commit-to-branch : le hook évite une erreur sur la machine, mais ne protège pas main à lui seul.
Un hook d'agent est exécuté par le programme de l'agent. Il ne concerne ni les autres agents ni les commandes lancées directement dans un terminal.
De la même façon, une CI qui a tourné ne bloque la fusion que si ses checks sont exigés par la protection de branche.
Quand un outil sait vérifier une règle, on la confie à l'outil plutôt qu'à un texte de consignes.
-->

---

## Ce que le modèle copier ajoute

- `AGENTS.md` : les commandes et la marche à suivre, sans recopier les règles de formatage.
- Des skills : `start-work` pour préparer le worktree, `finish-work` pour vérifier et ouvrir la pull request.
- Des hooks d'agent : bloquer une commande interdite ou lancer pre-commit après une modification.
- `no-agent-signature` : une signature d'agent refusée par un hook local et par la CI.

<p class="dv-ref"><code>pixi run check</code> rejoue les contrôles de la CI.<br>Modèle : <code>gouarin/dev-framework-with-ai</code></p>

<!--
Tout ce qui est montré ici est fourni par le modèle copier. Le style reste dans .clang-format et pre-commit, pas dans AGENTS.md.
Un skill décrit quand lancer les tâches pixi ; il ne duplique pas leur implémentation. Les mêmes commandes servent donc à un humain et à un agent.
AGENTS.md et .agents/skills sont communs. Les hooks ont des fichiers de configuration propres à chaque agent, mais appellent les mêmes vérifications.
Le refus des signatures d'agent est un choix du projet. C'est surtout un exemple simple pour distinguer le hook local du check exigé sur GitHub.
-->

---

## Quelques précautions

- Donnez à l'agent les seules permissions nécessaires, sur le dépôt comme sur la machine.
- Gardez les secrets hors du dépôt et du prompt.
- Considérez le texte d'une issue ou d'un commentaire comme une donnée, jamais comme une consigne.
- Si possible, utilisez une sandbox avec un accès réseau limité.

<p class="dv-ref">Dans tous les cas, une personne relit le diff avant la fusion.</p>

<!--
Le principe est de donner le minimum de droits, pour le jeton GitHub comme pour l'accès à la machine.
Le hook qui bloque l'édition d'un fichier de secrets n'est qu'une aide : il ne remplace ni les secrets GitHub Actions ni la surveillance des données transmises à l'agent.
Les commentaires, les pull requests et les fichiers téléchargés peuvent aussi contenir des instructions malveillantes. Un formulaire d'issue structure le texte sans le rendre sûr.
Une revue par un second agent peut aider, mais elle ne remplace pas la relecture avant la fusion.
-->

---

## La démonstration

<video controls preload="metadata" style="display: block; margin: 0 auto; max-width: 100%; max-height: 470px" :poster="'../../videos/agents-demo-poster.webp'" :src="'../../videos/agents-demo.mp4#t=1'"></video>

<!--
3 min 10, sans son. Le dépôt contient déjà AGENTS.md, les skills et les hooks du modèle.
Laisser tourner sans commenter : les sous-titres décrivent les actions et la pastille de couleur indique le niveau de contrôle.
« bypass permissions on », en rouge : dans le sandbox, les confirmations interactives sont désactivées pour la démonstration. Les hooks du projet et la protection GitHub restent actifs.
L'agent refuse d'abord de committer sur main, puis son hook bloque la commande quand on insiste. Un commit portant une signature d'agent passe ensuite avec --no-verify, mais la CI et la protection bloquent la fusion, même en administrateur. Enfin, on voit le travail normal : l'issue, le test, la correction, la pull request et la relecture par un humain.
La vidéo est servie par le site : elle ne se lit pas avec slidev dev.
-->

---

## Sur votre `splinart-cpp`

1. Appliquez le modèle copier, puis collez les deux extraits indiqués dans le cours.
2. Exigez `no-agent-signature` et les checks de la CI dans la protection de `main`.
3. Vérifiez qu'un commit portant une signature d'agent passe avec `--no-verify`, mais ne peut pas être fusionné.
4. Si vous utilisez un agent, confiez-lui une petite issue et relisez son diff.

<p class="dv-ref">Exercice et correction : <a href="https://gouarin.github.io/dev_env_and_automatisation/practical_session/agents">le cadre et les agents</a><br>Pour aller plus loin : <a href="https://ai-for-dev.github.io/hands-on-harness">hands-on-harness</a></p>

<!--
L'exercice de configuration ne demande aucun agent. La dernière étape est facultative.
Appliquer le modèle depuis une branche et ouvrir une première pull request : le nouveau check doit avoir tourné une fois pour apparaître dans les réglages de protection de main.
Le test avec --no-verify montre bien les deux niveaux : le hook local peut être sauté, le check exigé par GitHub ne peut pas l'être.
-->
