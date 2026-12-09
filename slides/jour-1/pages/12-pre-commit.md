---
layout: section
---

# pre-commit et cppcheck

Cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/practical_session/pre-commit">pre-commit, formatage et linter</a>

<!--
16h15–17h30, 1h15 aujourd'hui, puis 30 min demain (9h40–10h10).
17h25 : s'arrêter pour dire où reprendre demain.
-->

---
layout: figure
---

<ProcessFigure :step="5" :focus="['format', 'lint', 3, 5]" />

---

## Relire le fond plutôt que le formatage

- Le code de `splinart-cpp` mélange les styles et les noms de fonctions ne suivent pas de convention commune.
- pre-commit exécute clang-format et les autres hooks avant chaque commit.
- cppcheck complète cette vérification ; la CI exécute les deux, même si les hooks ne sont pas installés dans un clone.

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

## En local : installation et premier passage

- Lancez `pre-commit install` dans chaque nouveau worktree : les hooks appellent l'environnement pixi du worktree qui les a installés.
- Le premier passage reformate et échoue : relancez-le après avoir ajouté les fichiers modifiés, puis commitez.
- `no-commit-to-branch` refuse tout commit sur `main` : travaillez dans le worktree de la branche.
- Le `solve-group` commun aligne les versions des bibliothèques dans `default`, `test` et `lint`.

---

## En CI : deux vérifications différentes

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
