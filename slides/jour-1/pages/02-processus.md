---
layout: section
---

# La vie d'un projet open source

Ce que la formation met en place, et pourquoi

<!--
10h15, 25 min. Raconter une histoire, pas une liste d'outils.
-->

---
layout: figure
clicks: 9
---

<ProcessFigure :step="$clicks" />

<!--
Un clic par étape. Raconter :
[click] 0 : une idée, un développeur, un code qui marche chez lui.
[click] 1 : il faut un environnement que d'autres peuvent reproduire.
[click] 2 : des outils locaux, formatage, analyse statique, tests, documentation.
[click] 3 : pre-commit les lance avant chaque commit, sans y penser.
[click] 4 : le dépôt GitHub, la branche protégée, les pull requests.
[click] 5 : l'intégration continue relance tout, sur chaque pull request.
[click] 6 : la documentation est publiée automatiquement.
[click] 7 : versions et paquets sortent sans geste manuel.
[click] 8 : arrivent les utilisateurs.
[click] 9 : puis les contributeurs, qui reviennent par les issues et les pull requests. C'est pour eux que tout le cadre existe.
-->

---

## Pourquoi un cadre

- Les tâches répétitives finissent par être oubliées ou mal faites.
- Le temps des mainteneurs est la ressource la plus rare du projet.
- Les utilisateurs font confiance à un projet testé et versionné.
- Un contributeur reste si sa première pull request est simple à faire.

<!--
Demander : qui a déjà perdu une journée à cause d'une version de dépendance ? D'un formatage ? D'une release oubliée ?
-->

---

## Un rôle, plusieurs outils

| Rôle | C++ (la formation) | Python | Rust | Fortran |
|---|---|---|---|---|
| Environnement | pixi | pixi, uv | pixi, cargo | pixi |
| Formatage | clang-format | ruff format | rustfmt | fprettify |
| Analyse statique | cppcheck, clang-tidy | ruff, mypy | clippy | fortitude |
| Tests | googletest | pytest | cargo test | test-drive |
| Documentation | Sphinx, Doxygen | Sphinx, MkDocs | rustdoc | FORD |
| Avant commit | pre-commit | pre-commit | pre-commit | pre-commit |
| Intégration continue | GitHub Actions | GitHub Actions | GitHub Actions | GitHub Actions |
| Version | release-please | release-please | release-please | release-please |
| Paquet | conda | conda, PyPI | conda, crates.⁠io | conda |

<!--
Le message : la moitié basse du tableau est la même pour tous les langages, et c'est elle qui prend le plus de temps à mettre en place. C'est ce qu'on va faire.
-->

---

## Les étapes de la formation

1. Initialisation : l'environnement et le dépôt.
2. Première action : la CI sur trois systèmes.
3. pre-commit et cppcheck : les règles vérifiées par une machine.
4. Documentation : construite et publiée par la CI.
5. Travaux longs : les vérifications de nuit.
6. Versions et paquet : release-please, puis conda.

<!--
Chaque étape s'ouvre sur la figure, avec la partie concernée mise en évidence.
Vérifier où en est le téléchargement lancé à l'installation, puis pause.
-->
