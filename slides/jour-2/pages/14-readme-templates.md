---
layout: section
---

# Bonus : readme et templates

Cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/practical_session/readme-templates">readme et templates GitHub</a>

<!--
Sans créneau.
À présenter seulement si une partie du groupe a fini le packaging avant 17h05. Sinon, le mentionner à la conclusion.
-->

---
layout: figure
---

<ProcessFigure :step="9" :focus="[8, 9]" />

<!--
Étapes 8 et 9 : les utilisateurs et les contributeurs extérieurs. Tout ce qui précède est invisible pour eux s'ils ne savent pas par où entrer.
-->

---

## La porte d'entrée du dépôt

- Le readme répond en un écran : qu'est-ce que c'est, comment l'installer, comment s'en servir.
- Les formulaires d'issues demandent ce qu'il faut pour reproduire un bug, sans dix messages d'aller-retour.
- Le template de pull request rappelle les règles mises en place pendant l'atelier.

<p class="dv-ref">Deux pull requests, dans cet ordre : les templates, puis le readme.</p>

<!--
Les templates d'abord : GitHub ne les lit que sur main. La pull request du readme montre alors le template de pull request à l'œuvre.
-->

---

## Les formulaires d'issues

- `.github/ISSUE_TEMPLATE/*.yml` : `name`, `description`, `body`.
- `config.yml` : pas d'issue vierge, un lien vers la documentation.
- Un label absent du dépôt n'est pas ajouté, sans message d'erreur.
- `required` ne vaut que pour un dépôt public ; GitHub ne propose pas un formulaire invalide.

<!--
Labels d'un nouveau dépôt : bug, enhancement, question, documentation...
Les mainteneurs voient toujours l'issue vierge, sous « Maintainers only ».
Pour un bug de splinart-cpp, la ligne de commande avec --seed suffit à redessiner la même image.
-->

---

## Le readme et ses badges

- Nom, une phrase, des badges, une image, installation, usage, liens.
- Badge de workflow : `…/actions/workflows/ci.yml/badge.svg`, l'état sur `main`.
- shields.io pour la release, le paquet conda, la licence.
- Les commandes du readme se copient depuis le terminal, pas de mémoire.

<!--
L'image : tests/data/reference.png, la commande qui la dessine est dans tests/test_image.cpp.
Un readme trop long n'est plus lu : la documentation fait le reste.
-->

---

## Au-delà du C++, et correction

- Readme, badges et templates sont les mêmes pour tous les langages.
- Seuls changent les champs du formulaire : version de Python, du compilateur…
- Ensuite : `CONTRIBUTING.md`, code de conduite, `Insights > Community Standards`.

<p class="dv-ref">Correction : <code>material/7.readme-templates/solution</code><br>Remplacer <code>gouarin</code> et <code>votre_compte</code> par vos comptes.</p>
