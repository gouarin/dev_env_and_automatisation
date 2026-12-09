# Documentation

::: tip Objectifs de cette partie
- Mise en place de la documentation
- Utilisation de Sphinx couplé à Doxygen et Breathe
- Disponibilité de celle-ci sur GitHub Pages
:::

::: info Notions GitHub Actions abordées
- Construction d'artifact
- Connexion avec GitHub Pages
- Jouer sur les événements de déclenchement
- Condition sur l'exécution des travaux
:::

Nous allons à présent générer la documentation de notre logiciel et la rendre disponible via [GitHub Pages](https://pages.github.com/). Nous utiliserons [Sphinx](https://www.sphinx-doc.org), [breathe](https://breathe.readthedocs.io) et [doxygen](https://www.doxygen.nl/) pour générer la documentation en html. La configuration comporte un certain nombre d'étapes et nous ne souhaitons pas perdre de temps sur ce point. Nous avons néanmoins mis une partie [Mise en place de la documentation](#config-sphinx) à la fin de ce chapitre qui décrit les étapes si vous voulez le refaire plus tard.

::: info Avant de commencer
La pull request du chapitre précédent doit être fusionnée. Depuis la racine de votre dépôt, qui reste sur `main`, supprimez le worktree précédent, mettez `main` à jour et créez celui de ce chapitre (voir l'[aide-mémoire](cheat-sheet.md#travailler-dans-un-worktree))

```bash
git worktree remove worktree/add-pre-commit
git branch -D add-pre-commit
git pull
git worktree add -b add-doc worktree/add-doc
cd worktree/add-doc
pixi run -e lint pre-commit install
```

La dernière commande réinstalle les hooks pre-commit : ils pointent vers l'environnement pixi du worktree qui les a installés, et ce worktree vient d'être supprimé.
:::

Nous avons donc mis dans le répertoire `4.documentation/required_files` un répertoire `doc` qui contient la configuration et les fichiers markdown constituant la documentation. Il vous suffit de le copier dans votre worktree.

## Test local

Nous allons essayer de générer la documentation en local pour s'assurer que tout se passe correctement.

Comme pour l'analyse du code, les outils de documentation n'ont rien à faire dans l'environnement du projet. Nous allons leur donner un environnement `doc`. Contrairement à `lint`, il n'a pas besoin du compilateur ni des bibliothèques du projet : doxygen lit directement les fichiers sources. L'option `no-default-feature` crée un environnement qui ne contient que la feature `doc`. Ajoutez à votre `pixi.toml`

```toml
[feature.doc.dependencies]
sphinx = ">=8.2,<9"
pydata-sphinx-theme = ">=0.24.0,<0.25"
doxygen = ">=1.18.0,<2"
breathe = ">=5.1.0,<6"
myst-parser = ">=5.1.0,<6"
make = ">=4.4.1,<5"

[feature.doc.tasks]
doc = { cmd = "make html", cwd = "doc" }
```

et, dans la section `[environments]`, la ligne

```toml
doc = { features = ["doc"], no-default-feature = true }
```

La tâche `doc` appartient à la feature `doc` : elle n'existe que dans l'environnement `doc`. Lancez-la et vérifiez que tout se passe bien.

```bash
pixi run -e doc doc
```

::: tip html
Vous devriez avoir un dossier `doc/build/html` qui s'est créé. Il vous suffit d'ouvrir dans votre navigateur le fichier `index.html`.
:::

## Mise en place de l'action

Nous allons ajouter une action pour la documentation dans le dossier `.github/workflows` que nous appelons `doc.yml` qui se déclenchera au moment d'une pull request.

Écrivez l'action en vous appuyant sur ce que vous avez fait précédemment : seul l'environnement `doc` est nécessaire. Pour le moment, nous souhaitons juste faire ce que nous avons fait en local et mettre le répertoire `doc/build/html` dans une archive : voir l'action [upload-pages-artifact](https://github.com/actions/upload-pages-artifact).

::: tip Artifact
A la fin de cette étape, vous devriez avoir accès à une archive en allant dans les actions de votre dépôt. Si vous téléchargez cette archive et que vous regardez ce qu'il y a dedans, vous devriez retrouver le contenu du répertoire `doc/build/html`.
:::

## Configuration de GitHub Pages

Vous devez configurer GitHub Pages en allant dans les `Settings` de votre dépôt puis dans `Pages` et sélectionner pour les `Source` `GitHub Actions` comme sur cette image

![](./figures/pages.png)

Vous devez également ajouter dans votre fichier `doc.yml`, les lignes suivantes

```yaml
# One run at a time per branch: a new push cancels the previous run of the same branch
concurrency:
  group: pages-${{ github.ref }}
  cancel-in-progress: true
```

Ceci afin d'éviter que plusieurs actions essaient de générer le site en même temps pour une même branche. `github.ref` désigne la branche (ou la pull request) qui a déclenché le workflow : chaque pull request a son propre groupe, et une pull request n'annule jamais le travail d'une autre ni le déploiement de la branche principale.

::: info Pour plus d'information
[Using concurrency](https://docs.github.com/en/actions/using-jobs/using-concurrency)
:::

Vous pouvez à présent utiliser l'artifact créé précédemment pour GitHub Pages en ajoutant le travail suivant

```yaml
    deploy:
      runs-on: ubuntu-latest
      needs: build
      permissions:
        contents: read
        pages: write
        id-token: write
      environment:
        name: github-pages
        url: ${{ steps.deployment.outputs.page_url }}
      steps:
        - name: Deploy to GitHub Pages
          id: deployment
          uses: actions/deploy-pages@v5
```

::: info Plusieurs remarques sur cette étape

- Il n'est pas nécessaire de la faire si la construction de la documentation échoue : `needs: build`. Il faut le modifier en fonction du nom que vous avez mis pour le travail précédent.
- Pour déployer le site sur GitHub Pages, il faut des permissions et notamment le droit d'écriture :
    ```yaml
    permissions:
      contents: read
      pages: write
      id-token: write
    ```
- Le bloc `environment` déclare le déploiement dans l'environnement `github-pages` que GitHub crée quand vous activez Pages. L'adresse du site s'affiche alors dans le résumé du workflow.
:::

À la fin du processus, vous devriez être en mesure de voir la documentation à l'adresse suivante `https://votre_login.github.io/nom_projet` ou `https://votre_organisation.github.io/nom_projet`.

::: warning
Il y a plusieurs choses qui ne vont pas dans ce que nous venons de faire.
1. Est-ce que nous souhaitons que ce processus se déclenche uniquement au moment de la pull request ?
2. Est-ce que nous voulons que cette action soit réalisée également sur les fork ?
3. Est-ce que nous voulons que le GitHub Pages soit sur l'ensemble des branches ou seulement sur la branche principale ?
4. Est-ce que le processus `ci.yml` doit se déclencher à chaque fois que nous modifions la documentation ?
:::

Nous allons détailler chacun de ces points et voir comment faire avec GitHub Actions pour avoir un meilleur contrôle.

## Définir quand déclencher le workflow

Nous allons répondre ici aux points 1 et 4 où nous souhaitons avoir un déclenchement un peu plus fin. En effet, nous souhaitons que le workflow soit déclenché que si la pull request porte sur la branche principale. Nous aimerions par ailleurs que le workflow se déclenche au moment d'un `push` dans cette même branche principal. Enfin, nous aimerions pouvoir déclencher manuellement.

Tout se passe dans la partie qui se trouve au début du fichier `yaml` dans la section `on`. Jusqu'à présent, nous avons fait quelque chose de très simple en ne choisissant que `pull_request`. Mais, nous pouvons déclencher le workflow pour plein de types d'événements GitHub: [Events that trigger workflows](https://docs.github.com/actions/using-workflows/events-that-trigger-workflows).

Nous pouvons spécifier, lorsque nous sommes dans le cas d'une pull request, la branche cible sur laquelle porte la pull request pour déclencher le workflow. Voici un exemple

```yaml
on:
  pull_request:
    branches:
      - main
```

Ainsi, si vous faites une pull request sur une branche `dev`, ce workflow ne sera jamais exécuté.

Vous avez également l'événement `push` qui vous permet de déclencher le workflow si vous poussez les modifications dans une branche (comme par exemple lors d'une fusion d'une pull request dans une branche). Si vous ne spécifiez pas le nom de la ou les branches, le workflow sera exécuté à chaque fois. Mais comme pour le mot clé `pull_request`, vous pouvez spécifier la ou les branches. Voici un exemple

```yaml
on:
  push:
    branches:
      - main
```

Enfin, nous voulons pouvoir déclencher manuellement : cela se fait via l'événement `workflow_dispatch`.

Modifiez le workflow pour prendre en compte ce déclenchement plus fin pour la génération de la documentation.

Concernant le point 4, si nous ne faisons qu'écrire de la documentation dans le répertoire `doc`, il n'est peut-être pas nécessaire d'exécuter le workflow défini dans `ci.yml` car le code n'aura pas changé. Toujours dans la partie gérant les événements, il est possible d'indiquer des chemins indiquant que le workflow ne se déclenchera que si les changements ont été effectués dans ceux-ci. Voici un exemple

```yaml
on:
  pull_request:
    paths:
      - 'doc/**'
      - '.github/workflows/doc.yml'
```

Ici, le workflow sera exécuté que si le répertoire `doc` ou le workflow sont modifiés.

Nous pouvons également exclure des chemins comme dans l'exemple suivant

```yaml
on:
  pull_request:
    paths-ignore:
      - 'doc/**'
```

Modifiez le workflow `ci.yml` pour qu'il ne se déclenche pas si le répertoire `doc` est modifié. Testez.

## Définir quand déclencher les travaux

Nous allons à présent répondre aux points 2 et 3. Si nous déclenchons la génération de la documentation sur les forks, nous allons avoir la mauvaise surprise d'avoir des documentations du projet éparpillées un peu partout. Rappelons qu'à la fin du processus, vous aurez une documentation à l'adresse `https://votre_login.github.io/nom_projet` ou `https://votre_organisation.github.io/nom_projet`. Quelle est la documentation de référence ? Impossible de le savoir pour une personne qui est en dehors du projet. Nous voudrions donc spécifier le nom du répertoire GitHub qui est autorisé à déclencher le travail pour la création de l'artifact et que cet artifact ne soit utilisé par GitHub Pages que si la branche est la branche principale.

Nous allons utiliser une condition [if](https://docs.github.com/en/actions/using-jobs/using-conditions-to-control-job-execution) pour déclencher le travail sous certaines conditions.

Voici un exemple qui déclenche le travail que si nous sommes dans un répertoire GitHub spécifique

```yaml
jobs:
    my_job:
      if: github.repository == 'gouarin/splinart-cpp'
```

Voici un exemple qui déclenche le travail que si nous sommes dans un répertoire GitHub spécifique et sur la branche principale

```yaml
jobs:
    my_job:
      if: github.repository == 'gouarin/splinart-cpp' && github.ref == 'refs/heads/main'
```

Modifiez le workflow `doc.yml` pour que
- la compilation de la documentation ne se fasse que si vous êtes dans votre dépôt et non dans un fork,
- la mise en place de GitHub Pages à partir de l'artifact ne se fasse que si vous êtes dans votre dépôt et non dans un fork et que vous êtes sur la branche principale.

Vérifiez que tout fonctionne bien, puis faites un `Squash and merge`.

## Mise en place de la documentation {#config-sphinx}

Nous expliquons ici comment initialiser le répertoire documentation en utilisant les outils cités au début de ce chapitre : Sphinx, Breathe et Doxygen. Les deux derniers sont utilisés pour pouvoir mettre la documentation C++ des fonctions, classes... dans Sphinx.

Il nous faut d'abord créer l'architecture du répertoire Sphinx en utilisant la ligne de commande

```bash
sphinx-quickstart doc
```

Vous allez devoir répondre à un certain nombre de questions. Toutes vos réponses se trouveront dans un fichier `conf.py`. Vous pourrez donc revenir sur vos choix à tout moment.

Nous allons à présent configurer Doxygen. Vous devez aller dans le répertoire `doc` et créer un fichier de configuration `doxyfile` reconnue par celui-ci. Il suffit d'exécuter la ligne de commande

```bash
doxygen -g doxyfile
```

Il nous reste à modifier quelques entrées de ce fichier de la manière suivante

```txt
PROJECT_NAME = "splinart"
XML_OUTPUT = xml
INPUT = ../include
GENERATE_LATEX = NO
GENERATE_MAN = NO
GENERATE_RTF = NO
CASE_SENSE_NAMES = NO
GENERATE_HTML = NO
GENERATE_XML = YES
RECURSIVE = YES
QUIET = YES
JAVADOC_AUTOBRIEF = YES
WARN_IF_UNDOCUMENTED = NO
MACRO_EXPANSION = YES
PREDEFINED = IN_DOXYGEN
```

À partir de cette étape, si vous exécutez la ligne de commande

```bash
doxygen
```

vous devriez générer la documentation au format XML utilisé par Breathe.

Nous allons à présent ajouter les extensions nécessaires dans la configuration de Sphinx. À savoir

```python
extensions = ['breathe', 'myst_parser']
breathe_projects = { 'splinart': '../xml' }
```

::: info
Nous avons aussi ajouté l'extension [myst-parser](https://myst-parser.readthedocs.io) qui permet d'avoir un langage markdown enrichi. Si vous voulez des extensions particulières, il faut les ajouter dans la configuration de Sphinx. Nous avons ajouté la liste suivante

```python
myst_enable_extensions = [
    "amsmath",
    "attrs_inline",
    "colon_fence",
    "deflist",
    "dollarmath",
    "fieldlist",
    "html_admonition",
    "html_image",
    "replacements",
    "smartquotes",
    "strikethrough",
    "substitution",
    "tasklist",
]
```
:::

Nous allons maintenant changer le thème par défaut en mettant [pydata-sphinx-theme](https://pydata-sphinx-theme.readthedocs.io) dans le fichier de configuration

```python
html_theme = 'pydata_sphinx_theme'
```

Enfin, il faut modifier le fichier `Makefile` qui se trouve dans le répertoire `doc` pour que Doxygen soit déclenché à chaque fois que vous lancez la génération de la documentation. Voici le `Makefile` complet

<<< @/../material/4.documentation/required_files/doc/Makefile{makefile}

::: warning
Si vous êtes sous Windows, c'est le fichier `make.bat` qu'il faut modifier.
:::

Il ne vous reste plus qu'à écrire la documentation. Nous vous laissons regarder dans le répertoire `material/4.documentation/required_files/doc/source` pour voir un exemple. Dans le répertoire `api`, vous verrez l'utilisation de Breathe.
