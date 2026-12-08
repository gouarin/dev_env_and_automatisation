---
theme: default
title: "Tour d'horizon"
info: Cadre de développement et automatisation pour l'open source
lineNumbers: false
transition: slide-left
mdc: true
# GitHub Pages only serves index.html: a slide URL must stay in the hash (#/2)
routerMode: hash
fonts:
  sans: Iowan Old Style, Palatino Linotype, Palatino, Georgia
  serif: Iowan Old Style, Palatino Linotype, Palatino, Georgia
  provider: none
---

# Développement et automatisation

Cadre de développement pour l'open source

<div class="abs-br m-6 text-sm opacity-70">
Loïc Gouarin · CMAP/CNRS/École polytechnique
</div>

---

# Objectifs

- Améliorer et sécuriser son processus de développement
- Diffuser son travail de manière semi-automatique
- Comprendre le fonctionnement de GitHub Actions
- Mettre en place ses propres workflows

---

# Programme

<div class="grid grid-cols-2 gap-8">
<div>

### Tour d'horizon

- Environnement de développement
- Communication
- pre-commit et analyse statique
- Configuration du dépôt
- GitHub Actions

</div>
<div>

### Mise en pratique

- Initialisation avec pixi
- Première action
- pre-commit dans la CI
- Documentation
- Travaux longs
- Version et packaging

</div>
</div>

---

# Un fichier du cours

Les slides incluent les fichiers de `material/`, comme le site :

<<< @/../../material/3.pre-commit/solution/.pre-commit-config.yaml yaml {maxHeight:'300px'}
