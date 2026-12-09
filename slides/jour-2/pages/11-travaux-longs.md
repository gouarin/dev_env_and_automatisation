---
layout: section
---

# Travaux longs

Cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/practical_session/long-work">travaux longs</a>

<!--
11h55–12h30, déjeuner, puis 14h00–14h40 : 1h15 au total.
Facultatif si le groupe a plus de 45 min de retard : présenter quand même cette introduction, puis passer aux versions.
-->

---
layout: figure
---

<ProcessFigure :step="5" :focus="['lint', 5]" />

<!--
Toujours l'intégration continue, mais côté vérifications de nuit : clang-tidy est de l'analyse statique.
-->

---

## Toutes les vérifications n'ont pas leur place dans une pull request

- Sur une base de code importante, clang-tidy peut devenir trop coûteux pour chaque contribution.
- On le lance la nuit, sans faire attendre le contributeur.
- Le calcul du nombre de commits évite cette analyse quand `main` n'a pas changé depuis la veille.

---

## À la fin de l'étape

- `long_run.yml`, déclenché chaque nuit par `schedule`.
- Un travail compte les commits des dernières 24 h et expose `nb_commits`.
- Le travail `clang-tidy-check` ne tourne que si ce nombre est positif.

<Pipeline mono :stages="['check_new_commit|chaque nuit', 'clang-tidy-check|si nb_commits > 0']" />

---

## Cadence, sorties et première analyse

- `schedule` ne tourne que sur la branche par défaut, en UTC, souvent en retard : testez aussi sur `pull_request`.
- Sur un dépôt public, 60 jours sans activité désactivent le workflow entier.
- Une sortie se déclare deux fois : `>> "$GITHUB_OUTPUT"` dans l'étape, `outputs` dans le travail.
- Le premier passage de clang-tidy échoue : corrigez jusqu'à ce qu'il passe.

<!--
Outils à ajouter à la feature lint : clang-tools (clang-tidy, run-clang-tidy), clang (en-têtes internes), compdb depuis PyPI.
-extra-arg=-isystem$CONDA_PREFIX/include pour retrouver les en-têtes des dépendances conda.
Le fichier .clang-tidy est dans material/5.long-run/required_files. Exemple d'erreur : drawPiXel.
Réactiver un workflow désactivé : onglet Actions ou gh workflow enable.
-->

---

## Au-delà du C++, et rattrapage

- Le cron, les sorties de travaux et les conditions sont les mêmes partout.
- Les travaux longs peuvent être des tests de performance, des cas de validation, mypy en mode strict.

<p class="dv-ref">Correction : <code>material/5.long-run/solution</code><br>Sur GitHub : aucun réglage à refaire.</p>
