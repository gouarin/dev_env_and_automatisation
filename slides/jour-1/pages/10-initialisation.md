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

## Le support : splinart-cpp

- Un code de generative art en C++, sous licence BSD, déjà écrit.
- `include`, `src`, `examples` et `tests`.
- Dépendances : xtensor, OpenCV, CLI11, plus le compilateur, CMake, Ninja et googletest.
- Vous n'avez pas à comprendre ni à modifier le C++.

<!--
Montrer une image produite par splinart si possible.
-->

---

## Pourquoi commencer par l'environnement

- Le code compile chez son auteur. On veut qu'il compile chez tout le monde.
- Sur trois systèmes, avant même d'écrire la CI.
- Une commande par action : configurer, compiler, lancer, tester.

---

## À la fin de l'étape

- Un dépôt `splinart-cpp` sur GitHub, `main` protégée, squash merge activé.
- Un `pixi.toml` avec les dépendances et les tâches `configure`, `build`, `start`, `configure_test`, `build_test`, `test`.
- `pixi run test` passe.

---

## Les pièges

- Copiez `required_files` **en dehors** du dépôt du cours : pas de dépôt git dans un dépôt git.
- Ajoutez les plateformes tout de suite : `pixi workspace platform add linux-64 osx-arm64 win-64`.
- Le premier `pixi install` est long : lancez-le tôt.
- Les tâches s'enchaînent avec `depends-on`, tout se construit dans `.build`.
- Commitez `pixi.toml` **et** `pixi.lock`.

<!--
Sans écran (machine distante, WSL) : pixi run start ne peut pas ouvrir de fenêtre, utiliser .build/splinart-cpp --seed 42 --output cercle.png.
Le test image.same_as_reference compare l'image pixel par pixel : il attrape toute modification du dessin.
Protéger main dès maintenant : toutes les étapes suivantes passent par une pull request.
-->

---

## Au-delà du C++, et rattrapage

- Partout la même démarche : décrire les dépendances, verrouiller, nommer les commandes.
- En Python, les tâches deviennent `pytest` ou `python -m build`.

<p class="dv-ref">Correction : <code>material/1.pixi/solution</code> et <code>material/0.initialization/required_files</code><br>Sur GitHub : créer <code>splinart-cpp</code>, protéger <code>main</code>, activer le squash merge.</p>
