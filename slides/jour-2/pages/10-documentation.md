---
layout: section
---

# Documentation

1h30 · cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/practical_session/documentation">documentation</a>

---
layout: figure
---

<ProcessFigure :step="6" :focus="6" />

---

## Une documentation qui suit le code

- Sans génération automatique, les exemples et la référence d'API vieillissent indépendamment du code.
- Ici, le site est reconstruit pour les pull requests vers `main` et après chaque fusion.
- Seul le dépôt de référence publie sur son adresse GitHub Pages, pas les forks.

---

## À la fin de l'étape

- Le dossier `doc/` fourni, et un environnement pixi `doc` : Sphinx, MyST, Doxygen, Breathe.
- `pixi run -e doc doc` construit le site en local.
- `doc.yml` construit, dépose `doc/build/html` comme artifact, puis publie sur GitHub Pages.

<Pipeline mono :stages="['build', 'artifact|doc/build/html', 'deploy|main uniquement']" />

---

## Quatre questions à se poser

1. Quand le workflow doit-il se déclencher ?
2. Que se passe-t-il dans un fork ?
3. Depuis quelle branche publie-t-on ?
4. Faut-il relancer `ci.yml` quand seule la documentation change ?

<p class="dv-ref">Les réponses passent par <code>on</code> (<code>branches</code>, <code>paths-ignore</code>, <code>workflow_dispatch</code>) et <code>if</code> (<code>github.repository</code>, <code>github.ref</code>).</p>

<!--
C'est le cœur de l'étape. Faire dessiner le workflow final : pull requests vers main, push sur main, manuel ; build seulement dans le dépôt de référence ; deploy en plus seulement sur main ; ci.yml ignore doc/**.
L'exemple paths sert à expliquer, mais le doc.yml final de la correction ne filtre pas les chemins.
-->

---

## Avant le premier déploiement

- L'environnement `doc` n'a pas besoin du compilateur : `no-default-feature = true`.
- Réglez `Settings > Pages > Source` sur GitHub Actions avant le premier déploiement.
- Le déploiement demande des permissions et l'environnement `github-pages`.
- Avec les règles par défaut, le premier `deploy` depuis la pull request échoue : c'est l'échec attendu avant d'ajouter la condition sur `main`.

<!--
Permissions : contents: read, pages: write, id-token: write.
Le premier échec vient de la règle de protection de l'environnement github-pages, qui n'autorise que la branche principale. Le faire constater, puis le résoudre avec la condition sur le dépôt et github.ref == 'refs/heads/main', sans relâcher les protections.
Ajouter le bloc concurrency du cours. needs: build reprend le nom de votre travail. Dans github.repository, mettre son propre login.
-->

---

## Au-delà du C++, et rattrapage

- Doxygen et Breathe servent ici à intégrer l'API C++ dans Sphinx. En Python, on utilise directement Sphinx ou MkDocs ; en Rust, rustdoc.
- Le workflow reste le même : construire, déposer, publier depuis `main`, ignorer les forks.
- Pour aller plus loin : la fin du chapitre explique `sphinx-quickstart` et la configuration de Doxygen.

<p class="dv-ref">Correction : <code>material/4.documentation/solution</code><br>Sur GitHub : <code>Settings > Pages > Source : GitHub Actions</code>.</p>
