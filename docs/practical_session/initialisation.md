# Mise en place de la session pratique

::: tip Objectifs de cette partie
- Présenter le projet
- Créer l'environnement de développement avec pixi
:::

Dans le premier chapitre, nous avons fait le tour des outils à mettre en place pour définir le cadre de développement, favoriser et faciliter les interactions entre les différents acteurs gravitant autour d'un projet open source. Nous en avons présenté certain plus en détail.

Pour la suite, nous supposerons que

- vous avez installé pixi sur votre machine. Si ce n'est pas le cas, veuillez vous rendre à la section décrivant [pixi](../overview/environment.md#pixi).
- vous avez cloné le répertoire https://github.com/gouarin/dev_env_and_automatisation comprenant ce document, mais aussi le matériel pour la session pratique.

Nous allons à présent décrire l'ensemble des étapes nécessaires pour vous simplifier la vie et celle de vos utilisateurs et contributeurs.

## Présentation du projet

Nous allons nous appuyer sur un code C++ déjà écrit et prêt à l'emploi qui fait du [generative art](https://en.wikipedia.org/wiki/Generative_art) à partir de l'équation d'un cercle et de splines. Ce programme affiche des rendus de ce type

<figure>

![](./figures/splinart.png)

</figure>

L'idée vient du site [inconvergent](https://inconvergent.net/generative/sand-spline/).

Dans ce projet, l'arborescence est la suivante

<figure>

![](./figures/splinart-tree.png)

</figure>

- Les répertoires `include` et `src` contiennent les sources de l'application.
- Le répertoire `examples` donne un exemple très simple d'utilisation.
- Le répertoire `tests` teste l'application en utilisant [googletest](https://github.com/google/googletest).
- Le fichier `LICENSE` décrit une licence BSD.

Les dépendances du projet sont

- [xtensor](https://github.com/xtensor-stack/xtensor) qui permet de manipuler des conteneurs comme NumPy mais en C++.
- [OpenCV](https://github.com/opencv/opencv) pour afficher l'image.
- [cli11](https://github.com/CLIUtils/CLI11) pour créer rapidement des analyseurs de ligne de commande.

Le projet ne décrit pas encore son environnement de développement : c'est la première chose que vous allez faire.

## Initialisation du projet

Nous allons commencer par mettre l'ensemble des fichiers se trouvant dans le répertoire `material/0.initialization/required_files` dans un répertoire que vous aurez créé et qui se trouve en dehors du répertoire git que vous venez de cloner.

Vous pouvez maintenant initialiser le système de gestion de version pour ce répertoire en faisant

```bash
git init
```

Puis ajoutez l'ensemble des fichiers et faites votre premier commit.

## Initialisation du dépôt distant

Vous allez à présent créer un dépôt sur votre compte GitHub. Nous vous proposons de l'appeler `splinart-cpp`. Une fois que c'est fait, il ne vous reste plus qu'à ajouter le dépôt distant dans votre répertoire et à pousser votre premier commit sur `main`, en suivant les instructions proposées par GitHub.

::: info
Si vous ne savez pas comment faire : [création d'un dépôt](https://docs.github.com/repositories/creating-and-managing-repositories/creating-a-new-repository).
:::

Vous devrez ensuite configurer votre dépôt GitHub comme indiqué dans [Configurer son dépôt GitHub](../overview/depot.md). Une fois la branche `main` protégée, ce premier commit est le seul que vous pousserez directement dessus : toutes les modifications suivantes passeront par une pull request.

## Un worktree par pull request

Pour chaque pull request, vous allez travailler dans un *worktree* : un répertoire qui contient une autre branche du même dépôt. Le répertoire principal du dépôt reste sur `main` et sert seulement à le mettre à jour et à créer les worktrees. Les worktrees sont rangés dans un répertoire `worktree/` à la racine du dépôt. L'[aide-mémoire](cheat-sheet.md#travailler-dans-un-worktree) détaille le fonctionnement.

Ce répertoire ne doit pas apparaître dans `git status`. Depuis la racine du dépôt, ignorez-le localement

```bash
echo "worktree/" >> .git/info/exclude
```

Créez ensuite le worktree de cette première étape, sur une nouvelle branche `add-pixi`

```bash
git worktree add -b add-pixi worktree/add-pixi
cd worktree/add-pixi
```

Toutes les commandes de la suite de ce chapitre se lancent dans ce répertoire.

## Environnement de développement

Vous allez maintenant décrire avec pixi tout ce qu'il faut pour compiler, lancer et tester `splinart-cpp`. Le projet ne contient pas encore de fichier `pixi.toml` : vous allez le construire étape par étape. Si vous avez besoin d'un rappel sur les commandes, relisez la section [pixi](../overview/environment.md#pixi) ou l'[aide-mémoire](cheat-sheet.md).

### Créer le fichier `pixi.toml`

Dans le worktree `add-pixi`, initialisez pixi

```bash
pixi init
```

pixi crée un fichier `pixi.toml` qui ressemble à celui-ci

```toml
[workspace]
authors = ["Votre nom <votre@adresse.fr>"]
channels = ["conda-forge"]
name = "splinart-cpp"
platforms = ["osx-arm64"]
version = "0.1.0"

[tasks]

[dependencies]
```

- `[workspace]` décrit le projet. `channels` indique où pixi cherche les paquets : ici [conda-forge](https://conda-forge.org/). `platforms` ne contient que le système de votre machine.
- `[tasks]` contiendra les commandes du projet. Elle est vide pour l'instant.
- `[dependencies]` contiendra les paquets nécessaires. Elle est vide aussi.

pixi a également ajouté le répertoire `.pixi` à `.gitignore`, et créé un fichier `.gitattributes` pour que GitHub n'affiche pas `pixi.lock` dans les différences.

### Ajouter les plateformes

L'intégration continue tournera plus tard sous Linux, macOS et Windows. Ajoutez ces plateformes dès maintenant pour que les dépendances soient résolues pour chacune d'elles

```bash
pixi workspace platform add linux-64 osx-arm64 win-64
```

La ligne `platforms` du fichier `pixi.toml` contient maintenant ces trois plateformes, en plus de la vôtre si elle était différente.

### Ajouter les dépendances

Pour compiler et lancer l'application, le projet a besoin

- pour compiler : de `cxx-compiler`, `cmake` et `ninja` ;
- pour le code : de `xtensor`, `opencv` et `cli11`.

Ajoutez-les en une seule commande

```bash
pixi add cxx-compiler cmake ninja xtensor opencv cli11
```

Cette commande fait trois choses :

- elle écrit chaque paquet dans la section `[dependencies]`, avec un intervalle de versions compatibles, par exemple `cmake = ">=4.5.1,<5"` ;
- elle crée le fichier `pixi.lock`, qui fixe la version exacte de chaque paquet pour chacune des plateformes ;
- elle installe l'environnement dans le répertoire `.pixi` du projet.

La première installation peut prendre quelques minutes : l'environnement occupe environ 2 Go, surtout à cause du compilateur et d'OpenCV. Pour vérifier que les outils viennent bien de l'environnement pixi, lancez

```bash
pixi run cmake --version
```

N'ajoutez rien d'autre à cet environnement : c'est l'environnement par défaut, celui qu'installe une personne qui veut seulement utiliser le logiciel. Les tests auront leur propre environnement un peu plus bas, et les outils de formatage, d'analyse statique et de documentation viendront dans les chapitres qui en ont besoin, chacun dans son environnement (voir [Plusieurs environnements](../overview/environment.md#plusieurs-environnements)).

### Écrire les tâches

Une tâche donne un nom court à une commande. Vous les écrivez directement dans la section `[tasks]` de `pixi.toml`, avec votre éditeur. Toutes les tâches passent par CMake avec le générateur Ninja et construisent dans le répertoire `.build`.

Commencez par les deux commandes de base : configurer le projet en mode `Release`, puis compiler

```toml
[tasks]
configure = "cmake -G Ninja -S . -B .build -DCMAKE_BUILD_TYPE=Release"
build_ninja = "ninja -C .build"
```

Testez-les l'une après l'autre

```bash
pixi run configure
pixi run build_ninja
```

Pour ne pas avoir à lancer les deux commandes à chaque fois, une tâche peut dépendre d'autres tâches grâce à `depends-on`. Elle peut alors n'avoir aucune commande propre, ou en lancer une une fois ses dépendances terminées. Ajoutez sous les deux lignes précédentes

```toml
build = { depends-on = ["configure", "build_ninja"] }
start = { cmd = ".build/splinart-cpp", depends-on = ["build"] }
```

`pixi run build` configure puis compile, et `pixi run start` fait de même avant de lancer l'exécutable.

### Un environnement pour les tests

Les tests ont besoin de `gtest`, qui ne sert pas à utiliser le logiciel. Plutôt que de l'ajouter à l'environnement par défaut, vous allez créer une *feature* `test` et un environnement `test` qui la contient. Ajoutez à la fin de `pixi.toml`

```toml
[feature.test.dependencies]
gtest = ">=1.18.0,<2"

[feature.test.tasks]

[environments]
default = { solve-group = "default" }
test = { features = ["test"], solve-group = "default" }
```

- La feature `test` regroupe ce qui ne sert qu'aux tests : la dépendance `gtest`, et bientôt les tâches de test.
- L'environnement `test` contient les dépendances par défaut, plus celles de la feature `test`.
- Le `solve-group` commun impose les mêmes versions dans les deux environnements : les tests portent sur les bibliothèques utilisées pour compiler l'application.

Il reste à écrire les tâches de test dans la section `[feature.test.tasks]`, sur le modèle de celles de `[tasks]` :

- `configure_test`, qui configure avec les options `-DBUILD_TESTS=ON -DCMAKE_BUILD_TYPE=RelWithDebInfo` ;
- `build_test`, qui lance `configure_test` puis `build_ninja` ;
- `test`, qui lance `build_test` puis l'exécutable `.build/tests/test_splinart`.

`build_test` peut dépendre de `build_ninja` : les tâches de `[tasks]` existent dans tous les environnements qui contiennent les dépendances par défaut.

::: details Solution
```toml
[feature.test.tasks]
configure_test = "cmake -G Ninja -S . -B .build -DBUILD_TESTS=ON -DCMAKE_BUILD_TYPE=RelWithDebInfo"
build_test = { depends-on = ["configure_test", "build_ninja"] }
test = { cmd = ".build/tests/test_splinart", depends-on = ["build_test"] }
```
:::

La commande `pixi task list` affiche toutes les tâches que vous avez définies.

### Vérifier le résultat

Pour vérifier que tout fonctionne, lancez l'application

```bash
pixi run start
```

Une fenêtre doit s'ouvrir avec un cercle comme celui présenté plus haut. Le tracé dépend d'un tirage aléatoire : il change à chaque lancement. Avec l'option `--seed`, le même nombre donne toujours la même image, et l'option `--output` l'enregistre dans un fichier au lieu de l'afficher

```bash
.build/splinart-cpp --seed 42 --output cercle.png
```

Lancez ensuite les tests

```bash
pixi run -e test test
```

L'option `-e test` indique l'environnement dans lequel lancer la tâche ; pixi l'installe la première fois et met à jour `pixi.lock`. Comme la tâche `test` n'existe que dans cet environnement, pixi saurait le choisir seul, mais nous l'écrirons toujours : la commande montre ainsi où elle s'exécute, et c'est la même que dans l'intégration continue.

En plus des tests unitaires, le test `image.same_as_reference` dessine une image avec une graine fixe et vérifie qu'elle est identique, pixel par pixel, à `tests/data/reference.png`. C'est un test de non-régression : il échoue dès qu'une modification du code change le dessin. Si le changement est voulu, régénérez la référence avec la commande indiquée en tête de `tests/test_image.cpp`.

Quand tout fonctionne, ajoutez `pixi.toml`, `pixi.lock`, `.gitignore` et `.gitattributes` dans un commit, puis poussez la branche

```bash
git push -u origin add-pixi
```

Ouvrez la pull request sur GitHub et fusionnez-la avec `Squash and merge`. Le chapitre suivant commence par supprimer ce worktree et mettre `main` à jour.

::: info
Une correction de cette étape se trouve dans le répertoire `material/1.pixi/solution`. Si vous êtes bloqué, vous pouvez copier ses deux fichiers dans votre worktree.
:::

Vous êtes prêt pour la suite !

::: warning Important
La correction de chacune des étapes peut se retrouver dans le répertoire `material`.
:::
