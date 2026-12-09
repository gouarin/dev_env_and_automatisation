---
layout: section
---

# Installation

30 minutes, ensemble

<!--
9h45. Objectif : tout le monde lance `pixi run -e test test` avant 10h15, le téléchargement tourne pendant la suite.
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
git clone https://github.com/gouarin/dev_env_and_automatisation
```

- Copiez `material/1.pixi/solution` dans un dossier temporaire, avec les fichiers de `material/0.initialization/required_files`.
- Lancez `pixi run -e test test` dans ce dossier.
- Le premier lancement télécharge OpenCV et le compilateur : laissez-le tourner pendant la suite.

<!--
Le dossier temporaire doit être en dehors du dépôt du cours.
On ne regarde pas le résultat maintenant : on y revient avant la pause de 10h40.
-->
