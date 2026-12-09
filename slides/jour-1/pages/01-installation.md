---
layout: section
---

# Installation

Ensemble, avant de commencer

<!--
9h45–10h15, 30 min. Objectif : tout le monde lance la vérification commune avant 10h15, le téléchargement tourne pendant la suite.
-->

---

## Ce qu'il vous faut

- Un compte GitHub, connecté dans le navigateur.
- git configuré : `user.name` et `user.email`.
- Le droit de pousser sur GitHub, en SSH ou en HTTPS avec un jeton.
- pixi installé : `pixi --version` répond.

<p class="dv-ref">Cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/overview/environment#pixi">installer pixi</a></p>

<!--
Faire lever la main à ceux qui bloquent sur l'un des quatre points, et les aider en premier.
Tester l'accès en écriture : `ssh -T git@github.com` ou un push sur un dépôt de test.
-->

---

## Sous Windows

- Le compilateur de conda-forge (`cxx-compiler`) s'appuie sur les outils de compilation de Visual Studio.
- Ils s'installent à part, et c'est l'installation la plus longue.
- Si ce n'est pas fait, lancez-la maintenant.

<!--
Normalement vérifié avant la formation. Si un participant ne l'a pas fait, il lance l'installateur tout de suite et suit la figure pendant ce temps.
-->

---

## Vérification commune

```bash
pixi init verif
cd verif
pixi add cxx-compiler cmake ninja opencv
pixi run cmake --version
```

- Faites-le dans un dossier temporaire, en dehors du dépôt du cours.
- Si la version de CMake s'affiche, pixi sait résoudre, télécharger et installer des paquets de conda-forge.
- Le premier `pixi add` télécharge OpenCV et le compilateur : laissez-le tourner pendant la suite.
- Les paquets restent dans le cache de pixi : l'étape 1 n'aura pas à les télécharger de nouveau.

<!--
Pas de clone du dépôt ni de correction ici : les participants écrivent eux-mêmes le pixi.toml à l'étape 1.
On ne regarde pas le résultat maintenant : on y revient avant la pause de 10h40.
-->
