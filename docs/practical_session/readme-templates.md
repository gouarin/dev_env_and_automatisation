# Bonus : readme et templates GitHub

::: tip Objectifs de cette partie
- Écrire un readme qui présente le projet en un coup d'œil
- Afficher l'état du projet avec des badges
- Guider les rapports de bug et les demandes de fonctionnalités avec des formulaires d'issues
- Rappeler les règles du projet dans chaque pull request
:::

::: info Notions GitHub abordées
- Les badges de statut des workflows
- Les formulaires d'issues (*issue forms*) et le choix du formulaire
- Le template de pull request
:::

Ce chapitre est un bonus : il n'a pas de créneau dans l'atelier. Faites-le si vous avez fini le packaging en avance, ou plus tard sur votre projet.

Votre dépôt teste, documente, publie des versions et des paquets. Mais une personne qui arrive sur sa page GitHub ne voit encore qu'un readme qui contient une ligne, `# splinart-cpp`. Et si elle trouve un bug, rien ne lui dit ce dont vous avez besoin pour le reproduire. Le [tour d'horizon sur la communication](../overview/communication.md) explique pourquoi ces documents sont importants ; nous allons ici écrire les deux premiers que voit une personne extérieure : le readme et les templates d'issues et de pull requests.

::: info Avant de commencer
La dernière pull request du packaging doit être fusionnée. Depuis la racine de votre dépôt, qui reste sur `main`, supprimez le dernier worktree du packaging (remplacez `<branche>` par son nom), mettez `main` à jour et créez celui de ce chapitre (voir l'[aide-mémoire](cheat-sheet.md#travailler-dans-un-worktree))

```bash
git worktree remove worktree/<branche>
git branch -D <branche>
git pull
git worktree add -b github-templates worktree/github-templates
cd worktree/github-templates
pixi run -e lint pre-commit install
```

Ce chapitre comporte deux pull requests : les templates d'abord, le readme ensuite. Le worktree du readme se crée une fois la première fusionnée : les commandes sont données dans la section [Le readme](#le-readme).
:::

Pourquoi les templates d'abord ? GitHub ne lit les templates que sur la branche principale. Une pull request qui ajoute un template de pull request ne l'utilise donc pas elle-même ; la suivante, celle du readme, vous permettra de le voir à l'œuvre.

## Les templates d'issues

Quand une personne clique sur `New issue`, GitHub lui propose les templates du répertoire `.github/ISSUE_TEMPLATE`. Un template peut être un fichier Markdown, qui pré-remplit simplement la zone de texte, ou un formulaire décrit en YAML (*issue form*), avec des champs à remplir, des listes de choix et des champs obligatoires. Nous écrirons des formulaires : la personne voit tout de suite ce que vous attendez, et le résultat a toujours la même structure.

### Le formulaire de rapport de bug

Un formulaire commence par trois clés obligatoires, `name`, `description` et `body`, et peut fixer un titre et des labels pour l'issue créée. `body` est la liste des éléments du formulaire. Voici un exemple réduit, pour un tout autre logiciel

```yaml
name: Question
description: Ask how to do something.
labels: ["question"]
body:
  - type: textarea
    id: goal
    attributes:
      label: What are you trying to do?
    validations:
      required: true
  - type: dropdown
    id: os
    attributes:
      label: Operating system
      options:
        - Linux
        - Windows
```

Les types d'éléments sont `markdown` (un texte affiché, sans saisie), `input` (une ligne), `textarea` (plusieurs lignes), `dropdown` (une liste de choix) et `checkboxes`. Leurs attributs sont décrits dans [Syntax for GitHub's form schema](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-githubs-form-schema).

Créez le fichier `.github/ISSUE_TEMPLATE/1-bug-report.yml`. Demandez-vous ce qu'il vous faut pour reproduire un bug de `splinart-cpp` sans échanger dix messages :

- ce qui s'est passé, et ce qui était attendu ;
- la ligne de commande qui montre le problème : avec un `--seed`, vous redessinerez exactement la même image ;
- la version de `splinart-cpp`, la façon dont il a été installé (paquet conda ou sources) et le système d'exploitation ;
- la sortie de la commande.

::: tip `render`
Avec l'attribut `render: shell`, le texte saisi dans un `textarea` est affiché comme un bloc de code : la personne n'a pas à ajouter les backticks.
:::

### Les pièges

- **Les labels doivent exister.** GitHub n'ajoute pas un label absent du dépôt, et ne le signale pas. Un nouveau dépôt contient `bug`, `documentation`, `duplicate`, `enhancement`, `good first issue`, `help wanted`, `invalid`, `question` et `wontfix` : utilisez-les, ou créez vos labels dans l'onglet `Issues`, puis `Labels`.
- **Les `id` sont uniques** dans un formulaire, et ne contiennent que des lettres, des chiffres, `-` et `_`.
- **`required` ne s'applique qu'aux dépôts publics.** Dans un dépôt privé, tous les champs restent facultatifs.
- **Un formulaire invalide disparaît.** S'il ne respecte pas le schéma, GitHub ne le propose pas, sans autre message. Le hook `check-yaml` de pre-commit vérifie déjà que le fichier est du YAML valide, mais pas qu'il suit le schéma : relisez la documentation en cas de doute.

### Le formulaire de demande de fonctionnalité et le choix du formulaire

Ajoutez un second formulaire, `.github/ISSUE_TEMPLATE/2-feature-request.yml`, plus court : le besoin, l'usage envisagé (ligne de commande ou code C++), ce que la personne fait aujourd'hui à la place. Mettez-lui le label `enhancement`.

GitHub classe les templates par ordre alphabétique : le préfixe numérique fixe leur ordre dans la page de choix.

Enfin, le fichier `.github/ISSUE_TEMPLATE/config.yml` règle cette page de choix

- `blank_issues_enabled: false` retire l'issue vierge aux personnes extérieures. Celles qui ont les droits d'écriture sur le dépôt la gardent, sous le nom `Maintainers only` : ne soyez pas surpris de la voir encore.
- `contact_links` ajoute des liens vers d'autres endroits, chacun avec un `name`, une `url` et un `about`. Mettez-y le lien de votre documentation : une question d'utilisation y trouve sa réponse, sans passer par une issue.

La syntaxe est décrite dans [Configuring issue templates for your repository](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository#configuring-the-template-chooser).

## Le template de pull request

Une pull request n'a pas de formulaire : son template est un fichier Markdown qui pré-remplit la description. Créez `.github/pull_request_template.md`.

Il sert à deux choses

- donner la structure de la description : ce qui change, l'issue concernée, comment c'est testé ;
- rappeler les règles que vous avez mises en place pendant l'atelier, sous forme de cases à cocher : le titre en commit conventionnel (vérifié par `check-pr-title.yml`), les hooks pre-commit installés, les tests qui passent, la documentation à jour.

Les commentaires HTML `<!-- ... -->` ne s'affichent pas dans la pull request : utilisez-les pour les consignes qui n'ont pas à rester dans la description.

::: tip Titre de la pull request
Ces fichiers ne changent rien pour les utilisateurs de `splinart-cpp` : un titre `docs:` ou `chore:` convient, et release-please ne créera pas de version pour eux.
:::

Ouvrez la pull request, puis fusionnez-la. Testez ensuite les formulaires : cliquez sur `New issue` dans votre dépôt, vérifiez la page de choix, et ouvrez une issue avec chaque formulaire. Vérifiez que les labels sont bien ajoutés. Vous pouvez fermer ces issues ensuite.

## Le readme

La pull request des templates doit être fusionnée. Depuis la racine de votre dépôt, supprimez son worktree, mettez `main` à jour et créez celui du readme

```bash
git worktree remove worktree/github-templates
git branch -D github-templates
git pull
git worktree add -b readme worktree/readme
cd worktree/readme
pixi run -e lint pre-commit install
```

Réécrivez le fichier `readme.md`. Il doit répondre, sans faire défiler longtemps, à trois questions : qu'est-ce que c'est, comment l'installer, comment s'en servir. La documentation se charge du reste.

Nous vous proposons ce plan

1. le nom et une phrase qui dit ce que fait le logiciel ;
2. des badges ;
3. une image produite par `splinart-cpp` : `tests/data/reference.png` fait l'affaire, et le commentaire de `tests/test_image.cpp` donne la commande qui l'a dessinée ;
4. l'installation, avec le paquet conda du chapitre précédent et depuis les sources avec pixi ;
5. un exemple d'utilisation ;
6. des liens vers la documentation, vers les formulaires d'issues et vers la marche à suivre pour proposer une modification ;
7. la licence.

### Les badges

Un badge est une petite image qui affiche une information à jour : l'état de la CI, la dernière version, la licence... Il se clique pour aller au détail.

GitHub fournit un badge pour chaque workflow. Son adresse se construit à partir du nom du fichier du workflow

```markdown
[![CI](https://github.com/<compte>/splinart-cpp/actions/workflows/ci.yml/badge.svg)](https://github.com/<compte>/splinart-cpp/actions/workflows/ci.yml)
```

L'image est entre `[![...](...)]` et le lien qui l'entoure mène à la page du workflow. Ajoutez un badge pour la CI et pour la documentation.

Pour les autres informations, [shields.io](https://shields.io) fabrique des badges à partir de nombreuses sources. Par exemple

- `https://img.shields.io/github/v/release/<compte>/splinart-cpp` affiche la dernière release ;
- `https://img.shields.io/conda/vn/<channel>/splinart-cpp` affiche la version du paquet sur votre channel anaconda.org ;
- `https://img.shields.io/github/license/<compte>/splinart-cpp` affiche la licence.

::: warning Ce qu'affiche un badge de workflow
Le badge montre l'état du dernier passage du workflow sur la branche principale (ou, s'il n'y en a aucun, du dernier passage toutes branches confondues). Un workflow qui ne tourne que sur les pull requests ou à la main affichera donc un état qui ne reflète pas forcément `main`. Vous pouvez choisir la branche ou l'événement avec les paramètres `?branch=` et `?event=` : voir [Adding a workflow status badge](https://docs.github.com/en/actions/how-tos/monitor-workflows/add-a-status-badge).
:::

### Les pièges

- **Les chemins relatifs.** Une image ou un lien relatif, comme `tests/data/reference.png` ou `LICENSE`, est résolu par rapport au readme. Il fonctionne sur GitHub, mais pas si le readme est affiché ailleurs (sur anaconda.org, par exemple).
- **Les commandes du readme doivent marcher.** Copiez-les depuis votre terminal plutôt que de mémoire, et relancez-les avant de fusionner : c'est la première chose qu'une personne essaiera.
- **Pas de doublon avec la documentation.** Un readme trop long n'est plus lu et se désynchronise. Gardez l'essentiel et renvoyez vers la documentation.

Ouvrez la pull request : sa description est pré-remplie par votre template. Vérifiez le rendu du readme en l'ouvrant sur GitHub dans la branche `readme`, remplissez la description, puis fusionnez.

::: warning Important
La correction de cette partie se trouve dans le répertoire `material/7.readme-templates/solution`. Vous y trouverez le readme, les formulaires d'issues et le template de pull request. Remplacez `gouarin` par votre compte GitHub et `votre_compte` par votre channel anaconda.org.
:::

Pour aller plus loin, le [tour d'horizon](../overview/communication.md) présente aussi le fichier `CONTRIBUTING.md` et le code de conduite. GitHub vous indique les fichiers qui manquent encore dans l'onglet `Insights`, puis `Community Standards`.
