---
layout: section
---

# Initialisation

1h20 · cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/practical_session/initialisation">mise en place</a>

<!--
12h10, puis reprise à 14h00.
-->

---
layout: figure
---

<ProcessFigure :step="4" :focus="[1, 4]" />

<!--
Étapes 1 et 4 : l'environnement sur la machine locale, et le dépôt GitHub.
-->

---
layout: two-cols
---

## Le support : splinart-cpp

::left::

- Un programme de generative art en C++, sous licence BSD.
- Le code est fourni dans `include` et `src`, avec des exemples et des tests googletest.
- Il utilise xtensor, OpenCV et CLI11. CMake, Ninja et le compilateur servent à le construire.

::right::

![Un cercle généré par splinart-cpp](/splinart.png){.dv-splinart}

<!--
Le C++ n'est pas le sujet. Les participants ne l'écrivent pas ; ils corrigeront seulement quelques défauts relevés par cppcheck et clang-tidy.
-->

---

## Pourquoi commencer par l'environnement

- Le projet est fourni sans description de son environnement : c'est le premier manque à corriger.
- Décrivez les dépendances une fois, puis utilisez les mêmes commandes sur trois systèmes.
- La CI reprendra ensuite ces commandes au lieu de dupliquer la procédure.

---

## À la fin de l'étape

- Un dépôt `splinart-cpp` sur GitHub, `main` protégée, squash merge activé.
- Un `pixi.toml` dont l'environnement par défaut sert à compiler et lancer : `configure`, `build`, `start`.
- Un environnement `test` avec `gtest` et les tâches `configure_test`, `build_test`, `test`.
- `pixi run -e test test` passe.

---

## Avant de lancer les commandes

- Copiez `material/0.initialization/required_files` **en dehors** du dépôt du cours : pas de dépôt git dans un dépôt git.
- Ajoutez `linux-64`, `osx-arm64` et `win-64` dès l'initialisation pour que `pixi.lock` couvre la future CI.
- Le premier `pixi install` est long : lancez-le tôt.
- Les tâches s'enchaînent avec `depends-on`, tout se construit dans `.build`.
- `gtest` va dans la feature `test`, pas dans `[dependencies]`.
- Travaillez dans `worktree/add-pixi`, commitez `pixi.toml` **et** `pixi.lock`, puis ouvrez une pull request.

<!--
La commande pour les plateformes est : pixi workspace platform add linux-64 osx-arm64 win-64.
Sans écran (machine distante, WSL) : pixi run start ne peut pas ouvrir de fenêtre, utiliser .build/splinart-cpp --seed 42 --output cercle.png.
Le test image.same_as_reference compare l'image pixel par pixel : il attrape toute modification du dessin.
Protéger main dès maintenant : toutes les étapes suivantes passent par une pull request.
-->

---

## Au-delà du C++, et rattrapage

- Partout la même démarche : décrire les dépendances, verrouiller, nommer les commandes.
- En Python, les tâches deviennent `pytest` ou `python -m build`.

<p class="dv-ref">Correction : <code>material/1.pixi/solution</code> et <code>material/0.initialization/required_files</code><br>Sur GitHub : créer <code>splinart-cpp</code>, protéger <code>main</code>, activer le squash merge.</p>
