---
layout: section
---

# Tour d'horizon

Cinq rôles, dans l'ordre de la figure

<!--
10h55, 1h15. Trois approfondissements « si le temps le permet » sont à sacrifier en premier si les démos débordent.
-->

---

## « Ça marche chez moi »

- Des dépendances système différentes d'une machine à l'autre.
- Des versions qui dérivent entre deux installations.
- Une demi-journée perdue par chaque nouveau contributeur.

<p class="dv-ref">Cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/overview/environment">environnement de développement</a></p>

<!--
20 min pour l'environnement, démo comprise.
-->

---

## Les familles d'outils

- Les gestionnaires d'un langage : pip, cargo, npm.
- conda et pixi : des paquets binaires pour tous les langages, bibliothèques système comprises.
- Spack : compiler sa pile sur une machine de calcul.
- Nix et Guix : reproduire toute la chaîne à partir des recettes.

> Verrouiller les versions n'est pas reconstruire à l'identique.

<!--
Distinguer verrouillage (pixi.lock) et reproductibilité complète (Nix, Guix). Pour la formation, le verrouillage suffit.
-->

---

## pixi

- `pixi.toml` décrit les dépendances, les plateformes et les tâches.
- `pixi.lock` fixe les versions exactes, pour chaque plateforme.
- Plusieurs environnements dans un même projet : `default`, `lint`, `doc`.
- `pixi run` lance une tâche, `pixi shell` ouvre un shell dans l'environnement.

<!--
Démo, 5 min :
pixi init test-pixi
pixi add cxx-compiler cmake ninja
ajouter une tâche configure, puis pixi run configure.
Montrer pixi.toml et pixi.lock, pas seulement les commandes.
-->

---

## Faciliter l'ajout de code

- **Formatage** : on n'en discute plus en revue.
- **Analyse statique** : les erreurs que le formatage ne voit pas.
- **pre-commit** : un fichier, des hooks pour tous les langages, la même vérification en local et en CI.

<p class="dv-ref">Cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/overview/pre-commit">faciliter l'ajout de code</a></p>

<!--
15 min. Montrer l'exemple Func du cours, avant et après formatage.
Sur le même exemple : nommage, boucle infinie, erreur de compilation, que seul l'analyse statique ou le compilateur trouvent.
cppcheck pour les vérifications rapides, clang-tidy pour les travaux longs.
-->

---

## Le compromis

- Des hooks lents ne seront pas adoptés : gardez-les rapides.
- Les vérifications longues partent dans la CI, ou la nuit.
- `pre-commit install` reste nécessaire dans chaque clone.

<!--
Hooks génériques du cours : check-yaml, end-of-file-fixer, trailing-whitespace, no-commit-to-branch, en plus de clang-format.
-->

---

## Configurer son dépôt GitHub

- Protéger `main` : tout passe par une pull request.
- Squash merge : un commit par pull request, titre et description comme message.
- Supprimer automatiquement la branche fusionnée.

<p class="dv-ref">Cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/overview/depot">configurer son dépôt</a></p>

<!--
15 min, démo comprise. Démo : règle de protection, réglages des pull requests, onglet Actions.
Si le temps le permet : retirer le wiki, activer les Discussions.
-->

---

## Les commits conventionnels

```text
type(étendue): description
```

- `fix` corrige, `feat` ajoute, `docs` et `ci` ne touchent pas au code livré.
- Le type dit quel numéro de version change.
- release-please en tire la version et le changelog, le jour 2.

<!--
Lien avec SemVer : fix pour la version corrective, feat pour la version mineure. On y revient en détail le jour 2.
-->

---

## GitHub Actions

- Un **workflow** : un fichier YAML dans `.github/workflows/`.
- Il contient des **travaux** (jobs), chacun sur un runner Linux, macOS ou Windows.
- Chaque travail enchaîne des **étapes** : une commande, ou une action.
- `on` dit quand il se déclenche, `needs` enchaîne les travaux.

<p class="dv-ref">Cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/overview/intro-github-actions">GitHub Actions</a></p>

<!--
15 min. Partir de l'exemple Print hello du cours : name, on, jobs, runs-on, steps, run.
-->

---

## Ne pas réécrire ce qui existe

- Le Marketplace contient des milliers d'actions : `actions/checkout` en est une.
- Lisez la documentation d'une action avant de l'utiliser : entrées, versions, permissions.
- `act` lance un workflow en local, limité à Linux dans Docker.

<!--
Montrer qu'on peut créer un workflow depuis l'interface GitHub, sans faire la démo.
Si le temps le permet : GitHub Actions parmi les autres services, GitLab CI/CD.
-->

---

## La communication

- **Un utilisateur** demande : ai-je le droit, que fait-il, comment l'installer, comment m'en servir ?
- **Un contributeur** demande : où poser une question, comment signaler un bug, comment contribuer ?
- Licence, readme, documentation, `CONTRIBUTING.md`, templates d'issues, code de conduite.

<p class="dv-ref">Cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/overview/communication">la communication</a></p>

<!--
10 min. Ce n'est pas automatisable, mais c'est ce qui fait venir et rester les autres.
Le cours recommande d'écrire code, documentation et commits en anglais pour toucher un public large.
Si le temps le permet : les types de documentation.
-->
