---
layout: section
---

# Première action

1h · cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/practical_session/first-action">première action GitHub</a>

---
layout: figure
---

<ProcessFigure :step="5" :focus="5" />

---

## « Ça passe chez moi » ne suffit pas

- On veut la preuve, sur chaque pull request, que le projet compile.
- Et que les tests passent sur Linux, macOS et Windows.
- Sans que personne n'ait à le lancer à la main.

---

## À la fin de l'étape

- `.github/workflows/ci.yml`, déclenché sur `pull_request`.
- Une matrice de trois systèmes.
- Chaque travail installe pixi et lance `pixi run test`.
- La pull request est fusionnée en squash, avec un titre conventionnel.

---

## Le premier échec est voulu

- Le premier lancement s'arrête sur `pixi: command not found`.
- Le runner ne connaît pas pixi : cherchez une action qui l'installe dans le Marketplace.
- Lisez sa documentation : elle installe l'environnement à partir de `pixi.lock`.

<!--
Notes formateur, ne pas projeter avant la recherche : la correction utilise actions/checkout, prefix-dev/setup-pixi avec cache: true, puis pixi run test.
Donner le nom de l'action uniquement pour débloquer.
-->

---

## Les pièges

- Le workflow ne part que sur une pull request : pousser la branche ne suffit pas.
- Un `pixi.toml` modifié sans `pixi lock` fait échouer la CI.
- Dans une matrice, mettez les versions entre guillemets : `3.10` devient `3.1`.
- macOS et Windows sont lents : activez le cache de l'action.

---

## Au-delà du C++, et rattrapage

- Le workflow ne contient que `pixi run test`.
- En Python ou en Rust, seule la tâche change : la matrice, les déclencheurs et pixi restent.

<p class="dv-ref">Correction : <code>material/2.first-action/solution</code><br>Sur GitHub : aucun réglage à refaire.</p>
