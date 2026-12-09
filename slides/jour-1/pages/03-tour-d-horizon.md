---
layout: section
---

# Tour d'horizon

Cinq rôles, dans l'ordre de la figure

<!--
10h55–12h10, 1h15. Trois approfondissements « si le temps le permet » sont à sacrifier en premier si les démos débordent.
-->

---

## « Ça marche chez moi »

- Quelles bibliothèques faut-il installer, et dans quelles versions ?
- Le problème vient-il du code ou d'une dépendance mise à jour ?
- Comment une nouvelle personne peut-elle compiler et tester sans demander toutes les commandes ?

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
- Plusieurs environnements dans un même projet : `default` pour utiliser le logiciel, `test`, `lint`, `doc` pour le développer.
- `pixi run` lance une tâche, `pixi shell` ouvre un shell dans l'environnement.

<!--
Démo, 5 min :
pixi init test-pixi
pixi add cxx-compiler cmake ninja
ajouter une tâche configure, puis pixi run configure.
Montrer pixi.toml et pixi.lock, pas seulement les commandes.
-->

---
layout: two-cols
---

## Le formatage ne corrige pas le code

::left::

```cpp
int Func(std::vector<double>& a)
{
    for (std::size_t i = 0; i < 10; )
    {
        a[i] = 1.;
    }
}
```

::right::

- **clang-format** applique le style choisi, mais laisse `i` inchangé.
- **clang-tidy** signale la boucle infinie et peut vérifier le nommage.
- **pre-commit** lance les vérifications retenues avant chaque commit.

<p class="dv-ref">Cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/overview/pre-commit">faciliter l'ajout de code</a></p>

<!--
15 min. Cet exemple est déjà formaté : le problème de fond est toujours présent.
Dans le cours, l'appel Func(std::vector<double>(10)) produit aussi une erreur de compilation, car Func attend une référence non constante.
cppcheck servira aux vérifications rapides, clang-tidy aux travaux longs.
-->

---

## Automatiser sans ralentir

- Choisissez des hooks rapides, sinon ils seront contournés.
- Réservez les analyses coûteuses à un workflow de nuit.
- Installez les hooks après chaque clone avec `pre-commit install`.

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

- `fix` décrit une correction, `feat` une fonctionnalité ; ils font évoluer le numéro de version.
- `docs`, `ci` ou `chore` renseignent l'historique, mais ne suffisent pas à déclencher une release avec notre configuration.
- release-please utilise ces titres pour préparer le changelog et la version, le jour 2.

<!--
Lien avec SemVer : fix pour la version corrective, feat pour la version mineure. On y revient en détail le jour 2.
-->

---
layout: two-cols
---

## Un premier workflow

::left::

```yaml
name: "Print hello"

on: pull_request

jobs:
  print-hello:
    runs-on: ubuntu-latest
    steps:
      - run: echo "Hello !!!"
```

::right::

- `on` choisit l'événement : ici, une pull request.
- Le travail `print-hello` s'exécute sur un runner Ubuntu.
- Son unique étape lance une commande shell.
- Avec plusieurs travaux, `needs` définit leurs dépendances.

<p class="dv-ref">Cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/overview/intro-github-actions">GitHub Actions</a></p>

<!--
15 min. Faire lire le fichier de haut en bas. Un workflow est un fichier de .github/workflows/, composé de travaux, eux-mêmes composés d'étapes.
-->

---

## Ne pas réécrire ce qui existe

- Le [Marketplace](https://github.com/marketplace?type=actions) contient des milliers d'actions : `actions/checkout` en est une.
- Lisez la documentation d'une action avant de l'utiliser : entrées, versions, permissions.
- `act` lance un workflow en local : Linux dans Docker, macOS et Windows directement sur la machine.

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
10 min. Ces fichiers répondent aux questions avant même le premier échange avec les mainteneurs.
Le cours recommande d'écrire code, documentation et commits en anglais pour toucher un public large.
Si le temps le permet : les types de documentation.
-->
