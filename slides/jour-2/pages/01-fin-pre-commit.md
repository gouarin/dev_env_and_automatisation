---
layout: default
---

## Le `ci.yml` à la fin de pre-commit

<Pipeline mono :stages="[['pre-commit', 'cppcheck'], 'tests|Linux, macOS, Windows']" />

- `tests` dépend des deux vérifications rapides avec `needs`.
- Si `pre-commit` ou `cppcheck` échoue, les tests ne démarrent pas.

<!--
9h40–10h10, 30 min, la fin du chapitre commencé hier.
-->

---

## Reprendre là où vous en êtes

- Le chapitre : <a href="https://gouarin.github.io/dev_env_and_automatisation/practical_session/pre-commit">pre-commit, formatage et linter</a>.
- En retard : repartez de `material/3.pre-commit/solution`.
- N'oubliez pas `pixi run -e lint pre-commit install` dans votre clone.
- À jour : passez au <a href="https://gouarin.github.io/dev_env_and_automatisation/practical_session/documentation">chapitre documentation</a>.
