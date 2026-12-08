---
layout: section
---

# pre-commit et cppcheck

1h15 aujourd'hui, 30 min demain · cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/practical_session/pre-commit">pre-commit, formatage et linter</a>

---
layout: figure
---

<ProcessFigure :step="5" :focus="[2, 3, 5]" />

---

## Des règles vérifiées par une machine

- Le code de `splinart-cpp` est mal formaté et ne suit aucune convention.
- Sans règle écrite, chaque contributeur apporte la sienne.
- On vérifie en local avant le commit, et en CI pour ceux qui n'ont pas installé les hooks.

---

## À la fin de l'étape

- Un environnement pixi `lint` : pre-commit et cppcheck.
- `.pre-commit-config.yaml` et `.clang-format`.
- Dans `ci.yml`, deux travaux rapides, puis les tests :

<Pipeline mono :stages="[['pre-commit', 'cppcheck'], 'tests|Linux, macOS, Windows']" />

<!--
needs prend l'identifiant du travail, pas son titre. À la fin, tests dépend de pre-commit et de cppcheck.
-->

---

## Les pièges en local

- `pre-commit install` dans chaque clone, sinon les hooks ne tournent pas.
- Le premier passage reformate et échoue : ajoutez les fichiers, recommitez.
- `no-commit-to-branch` refuse tout commit sur `main` : travaillez sur une branche.
- L'environnement `lint` garde le même `solve-group` que `default`.

---

## Les pièges en CI

- `pre-commit` : une action dédiée du Marketplace, sur un seul système.
- `cppcheck` : l'environnement `lint` avec `setup-pixi`, et le shell `pixi run -e lint bash {0}`.
- cppcheck lit `.build/compile_commands.json` : configurez CMake avec `CMAKE_EXPORT_COMPILE_COMMANDS=ON`.
- Le premier passage échoue sur une variable `unused` : c'est voulu.

<!--
Les diagnostics vont dans cppcheck_err.txt : l'étape suivante l'affiche et échoue s'il n'est pas vide.
Copier le fichier de suppressions .cppcheck depuis material/3.pre-commit/required_files.
Notes formateur, ne pas projeter avant la recherche : la correction utilise actions/setup-python et pre-commit/action.
-->

---

## Au-delà du C++, et reprise demain

- pre-commit est le même pour tous les langages : ruff pour Python, rustfmt et clippy pour Rust.
- « Vérifications rapides, puis tests » vaut pour tout projet.

<p class="dv-ref">Correction : <code>material/3.pre-commit/solution</code>, puis <code>pixi run -e lint pre-commit install</code><br>Demain 9h40 : on reprend ce chapitre là où vous en êtes.</p>

<!--
17h25 : dire où chacun reprend demain.
-->
