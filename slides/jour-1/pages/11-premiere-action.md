---
layout: section
---

# Première action

Cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/practical_session/first-action">première action GitHub</a>

<!--
15h00–16h00, 1h, puis pause jusqu'à 16h15.
-->

---
layout: figure
---

<ProcessFigure :step="5" :focus="5" />

---

## « Ça passe chez moi » ne suffit pas

- Votre machine ne teste qu'une configuration, avec les outils déjà installés.
- Sur chaque pull request, un runner propre vérifie la compilation et les tests.
- La matrice exécute les mêmes tests sous Linux, macOS et Windows, avec des résultats visibles par tous les relecteurs.

---

## À la fin de l'étape

- `.github/workflows/ci.yml`, déclenché sur `pull_request`.
- Une matrice de trois systèmes.
- Chaque travail installe pixi et lance `pixi run -e test test`.
- Pour aller plus loin : un travail de plus sous Linux, compilé avec Clang.
- La pull request est fusionnée en squash, avec un titre conventionnel.

<!--
Avec cxx-compiler, chaque OS a déjà son compilateur : GCC sous Linux, Clang sous macOS, Visual Studio sous Windows. Le travail Clang sous Linux passe par un environnement pixi test-clang et un include dans la matrice ; la solution est dans le cours, pas dans material.
-->

---

## Le premier échec est voulu

- Le premier lancement s'arrête sur `pixi: command not found`.
- Le runner ne connaît pas pixi : cherchez une action qui l'installe dans le [Marketplace](https://github.com/marketplace?type=actions).
- Dans sa documentation, repérez comment elle exploite `pixi.lock` et comment activer le cache.

<!--
Notes formateur, ne pas projeter avant la recherche : la correction utilise actions/checkout, prefix-dev/setup-pixi avec environments: test et cache: true, puis pixi run -e test test.
Donner le nom de l'action uniquement pour débloquer.
-->

---

## Les points qui font échouer la CI

- Le workflow ne part que sur une pull request : pousser la branche ne suffit pas.
- Un `pixi.toml` modifié sans `pixi lock` rend le lockfile incohérent avec le projet.
- Les premières installations sur macOS et Windows sont longues : activez le cache de l'action.

---

## Au-delà du C++, et rattrapage

- Le workflow ne contient que `pixi run -e test test`.
- En Python ou en Rust, seule la tâche change : la matrice, les déclencheurs et pixi restent.

<p class="dv-ref">Correction : <code>material/2.first-action/solution</code><br>Sur GitHub : aucun réglage à refaire.</p>
