---
layout: section
---

# Le paquet conda

Cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/practical_session/packaging#packaging-conda">packaging conda</a>

<!--
16h00–17h05, 1h05, dont 15 min d'introduction.
-->

---
layout: figure
---

<ProcessFigure :step="8" :focus="7" />

<!--
Étape 7, côté paquet : ce qui arrive chez les utilisateurs.
-->

---

## D'abord en local, ensuite dans la CI

- Construisez et installez d'abord le paquet localement : vous distinguerez une erreur de recette d'une erreur de workflow.
- Une fois cette chaîne validée, une release publiée suffit à construire et déposer le paquet.

<Pipeline :stages="['Recette', 'Paquet local', 'Test', 'anaconda.org', 'conda.yml']" />

---

## La recette et le test

- `recipe.yaml`, `build.sh` et `build.bat` ; la version vient de `VERSION`.
- `pixi exec rattler-build` construit sans toucher aux dépendances du projet.
- Testez dans un projet `test-splinart` séparé : le channel local `output`, puis le vôtre.
- `conda-forge` en premier, votre channel ensuite.

<!--
VERSION=$(cat version.txt), ou son équivalent PowerShell.
Ajouter output/ au .gitignore. Pour reconstruire la même version, supprimer output d'abord.
Le test de la recette vérifie que splinart-cpp --help répond.
-->

---

## `conda.yml`

- Il construit sur chaque pull request, sur demande et à chaque release publiée.
- Il ne dépose sur anaconda.org que pour une release.
- Quatre runners : Linux, macOS Intel, macOS Apple Silicon, Windows.
- Pour créer la release de test avec release-please, il faut un commit `feat:` ou `fix:` depuis la précédente.

<!--
run-install: false : la construction n'a pas besoin de l'environnement du projet.
L'étape Read the version exporte VERSION via GITHUB_ENV avec shell: bash, y compris sous Windows.
Runners : ubuntu-latest, macos-15-intel, macos-latest, windows-latest.
-->

---

## Avant de publier

- Ne commitez jamais le jeton anaconda.org : secret `ANACONDA_TOKEN`, transmis via `ANACONDA_API_KEY`.
- Remplacez `votre_compte` par le vôtre.
- Sans commit `feat` ou `fix` depuis la dernière release, release-please ne fait rien.

---

## Au-delà du C++, et rattrapage

- release-please et les commits conventionnels ne dépendent pas du langage.
- Le paquet, si : conda pour tous, PyPI pour Python, crates.io pour Rust.
- Pour une vraie diffusion, visez conda-forge plutôt qu'un channel personnel.

<p class="dv-ref">Correction : <code>material/6.packaging/solution</code><br>Sur GitHub : release <code>v0.0.1</code>, secrets <code>RELEASE_PLEASE</code> et <code>ANACONDA_TOKEN</code>, droit de créer des pull requests.</p>
