# Environnement de développement

::: tip Objectifs de cette partie
- Définir ce qu'est un environnement de développement
- Présenter les différents modèles
- Comprendre les enjeux associés
- Utiliser pixi pour illustrer la mise en place d'un environnement de développement
:::

## Présentation générale

La mise en place d'un cadre de développement passe par la définition des outils et des dépendances nécessaires pour développer et tester son application ou sa bibliothèque. Le but est que toute personne désireuse de s'investir dans le projet puisse le faire rapidement et simplement. De plus, si un problème se présente lors de l'installation ou de la phase de test, les itérations pour résoudre le problème seront réduites, car l'environnement de développement est figé. Il y a donc de forte chance que le problème vienne de notre application et non de la mise à jour d'une dépendance.

Nous retrouvons dans de nombreux langages des outils de gestion de paquets plus ou moins aboutis. La spécification de l'environnement peut se faire via un fichier écrit entièrement par une personne. C'est le cas par exemple du fichier `requirements.txt` utilisé par [pip](https://pypi.org/project/pip/) que nous retrouvons dans le langage Python permettant de décrire un ensemble de paquets. Le problème avec cette démarche est qu'il est facile d'oublier une dépendance et qu'il est difficile de définir clairement les versions souhaitées. Le même type de difficultés est rencontré dans l'univers [conda](https://docs.conda.io) et notamment [conda-forge](https://conda-forge.org/) qui rassemble un ensemble de paquets créés et diffusés par la communauté. Ces paquets n'ont pas de langages de programmation particuliers. Nous retrouvons des paquets écrits en C++, Python, R, ... La mise en place d'un environnement de développement `conda` passe par l'écriture d'un fichier `environment.yml` qui est source d'erreurs humaines. [Spack](https://GitHub.com/spack/spack), quant à lui, permet de décrire les recettes de compilation de notre logiciel ainsi que celles de ses dépendances.

Les systèmes de gestion de paquets [yarn](https://yarnpkg.com) pour les projets JavaScript, [cargo](https://doc.rust-lang.org/cargo/) pour les projets Rust ou [poetry](https://python-poetry.org/) pour le langage Python mettent à jour cette liste de paquets. Pour chacun d'entre eux, un fichier local au projet indique les paquets installés. Lorsqu'une nouvelle dépendance est installée, celle-ci est directement ajoutée à ce fichier en spécifiant une version. Il existe également un autre fichier (généralement avec l'extension `.lock`) permettant de réinstaller à l'identique pour l'OS et l'architecture concernés.


::: warning
Toutes les solutions décrites jusqu'ici s'appuient à un moment donné sur la pile logicielle du système d'exploitation, mais surtout reposent sur la disponibilité de binaires mis à disposition dont on ne connaît pas les recettes de compilation ni combien de temps ces binaires seront disponibles. Ces outils permettent donc de décrire la pile logicielle nécessaire la plus récente, mais sans être en capacité de la reproduire une fois que les binaires auront disparu.
:::

Les outils [Nix](https://nixos.org/) et [Guix](https://guix.gnu.org/) vont un cran plus loin. La reproductibilité fait partie intégrante de leur conception. Les deux outils s'appuient uniquement sur le noyau du système d'exploitation linux et fournissent donc l'intégralité de la pile logicielle. Ils stockent l'historique de toutes les recettes de compilation de tous les paquets qu'ils proposent et vous êtes ainsi assurés d'avoir le même environnement de développement au bit près demain et dans cinq ans. Si les versions binaires des paquets ne sont plus disponibles, il est toujours possible de tout recompiler. Ces systèmes sont intéressants pour un usage en calcul scientifique et notamment dans la mise en place d'environnements de développement et de production sur des machines HPC, ils sont assez simples d'utilisation. Ils ne fonctionnent cependant que sous linux et leur courbe d'apprentissage peut être assez raide lorsqu'il s'agit de d'écrire des paquets.

Dans le cadre de cet atelier, nous allons utiliser [pixi](https://pixi.sh/), apparu en 2023. Il s'appuie sur conda mais gère la liste des dépendances à la manière de yarn ou cargo.

## pixi {#pixi}

pixi va être utilisé dans la suite pour mettre en place l'environnement de développement qui va nous servir tout au long de cet atelier. C'est pourquoi, nous allons détailler ici son utilisation.

### Installation

Pour installer pixi, il suffit de taper cette ligne de commande dans un terminal

::: code-group
```bash [Linux & macOS]
curl -fsSL https://pixi.sh/install.sh | bash
```
```powershell [Windows]
powershell iwr -useb https://pixi.sh/install.ps1 | iex
```
:::

::: info
Pour vérifier que tout s'est bien passé, vous pouvez essayer d'afficher l'aide

```bash
pixi --help
```

:::

### Création de l'environnement

Nous allons voir à présent comment a été créé l'environnement afin de bien comprendre le fonctionnement. Nous verrons ensuite comment le recréer sans passer par toutes ces étapes.

Nous allons donc initialiser un nouveau projet en faisant dans un terminal

```bash
pixi init test-pixi
cd test-pixi
```

Notre projet a plusieurs dépendances et nous allons les installer au fur et à mesure. L'application est écrite en C++ et nous choisirons [CMake](https://cmake.org/) pour compiler et installer celle-ci. Pour installer ces dépendances, il suffit d'utiliser la commande `add` de pixi.

```bash
pixi add cxx-compiler cmake
```

À la fin de cette étape, nous avons deux nouveaux fichiers : `pixi.toml` et `pixi.lock`. Le contenu de `pixi.toml` est le suivant

```toml
[workspace]
authors = ["Loic Gouarin <loic.gouarin@gmail.com>"]
channels = ["conda-forge"]
name = "test-pixi"
platforms = ["osx-arm64"]
version = "0.1.0"

[tasks]

[dependencies]
cxx-compiler = ">=2.0.0,<3"
cmake = ">=4.4.5,<5"
```

::: warning
Vous n'avez pas forcément la même plateforme. Les plateformes possibles sont : `win-64`, `linux-64`, `osx-64`, `osx-arm64`. Vous pouvez les ajouter au fur et à mesure. Il est également possible d'avoir un comportement différent en fonction de celle-ci ([Multi platform](https://pixi.sh/latest/workspace/multi_platform_configuration/)).
:::

Comme dans le cas de nodejs avec le répertoire `node_modules`, vous avez à présent un répertoire `.pixi` dans lequel vous avez votre environnement conda.

Pour utiliser cet environnement, vous avez deux possibilités: la commande `run` ou la commande `shell`.

La commande `run` est suivie de la commande que vous voulez exécuter dans l'environnement. Par exemple

```bash
pixi run cmake --version
```

alors que la commande `shell` vous place directement dans un shell lié à l'environnement dans lequel vous pouvez exécuter un ensemble de commandes. Par exemple

```bash
pixi shell
cmake --version
exit
```

### Mise en place de tâches

L'autre avantage de pixi est la possibilité de mettre en place des tâches et de les appeler via pixi. Prenons l'exemple de la configuration du projet via CMake. Il suffit de rajouter une entrée `[tasks]` dans le fichier `pixi.toml`

```toml
# Configures CMake
configure = { cmd = [
    "cmake",
    # Use the cross-platform Ninja generator
    "-G",
    "Ninja",
    # The source is in the root directory
    "-S",
    ".",
    # We wanna build in the .build directory
    "-B",
    ".build",
] }
```

::: warning
Il ne faut pas oublier d'installer `ninja` pour que cette tâche fonctionne.
:::

::: tip Remarque
La commande peut aussi s'écrire en une seule chaîne de caractères : `configure = "cmake -G Ninja -S . -B .build"`. La forme en liste permet de commenter chaque argument.
:::

Pour exécuter cette tâche, il suffit de taper la ligne de commande suivante dans un terminal

```bash
pixi run configure
```

Nous allons par la suite utiliser ces tâches pour décrire comment compiler le projet, comment réaliser les tests, la documentation, ...

### Plusieurs environnements

Toutes les personnes qui récupèrent le projet n'ont pas les mêmes besoins. Une personne qui veut seulement compiler et utiliser le logiciel n'a besoin ni du framework de tests, ni des outils d'analyse du code, ni de ceux qui génèrent la documentation. Avec un seul environnement, elle les installerait pourtant tous.

pixi permet de découper l'environnement en deux notions :

- une **feature** regroupe des dépendances, et éventuellement des tâches, autour d'un même usage : `test`, `lint`, `doc`... ;
- un **environnement** est une combinaison de features. L'environnement `default` contient les dépendances de la section `[dependencies]`, et c'est celui qu'utilisent `pixi install` et `pixi run` quand on ne précise rien.

En gardant dans `[dependencies]` le strict nécessaire pour compiler et lancer le logiciel, l'environnement par défaut reste léger. Chaque usage supplémentaire a son propre environnement

```toml
[dependencies]
cxx-compiler = ">=2.0.0,<3"
cmake = ">=4.4.5,<5"
ninja = ">=1.13.2,<2"

[feature.test.dependencies]
gtest = ">=1.18.0,<2"

[feature.test.tasks]
test = "ctest --test-dir .build"

[feature.lint.dependencies]
cppcheck = ">=2.22.0,<3"

[feature.doc.dependencies]
doxygen = ">=1.18.0,<2"
sphinx = ">=8.2,<9"

[environments]
default = { solve-group = "default" }
test = { features = ["test"], solve-group = "default" }
lint = { features = ["lint"], solve-group = "default" }
doc = { features = ["doc"], no-default-feature = true }
```

- Les environnements `test` et `lint` contiennent les dépendances par défaut, plus celles de leur feature.
- `no-default-feature = true` retire les dépendances par défaut : l'environnement `doc` n'a pas besoin du compilateur pour générer la documentation.
- Le `solve-group` commun impose les mêmes versions dans tous les environnements du groupe : les tests et l'analyse portent sur les bibliothèques réellement utilisées pour compiler.

On choisit l'environnement avec l'option `-e`

```bash
pixi install                 # environnement par défaut seulement
pixi install -e test         # environnement de test
pixi run -e lint cppcheck --version
pixi shell -e doc
```

Une tâche définie dans une feature n'existe que dans les environnements qui l'incluent. Quand un seul environnement la propose, pixi le choisit tout seul : `pixi run test` s'exécute dans l'environnement `test`. Dans ce cours, nous préciserons tout de même l'environnement (`pixi run -e test test`) pour qu'il soit toujours visible dans la commande.

::: tip
Tout cela peut aussi se faire en ligne de commande

```bash
pixi add --feature test gtest
pixi workspace environment add test --feature test --solve-group default
pixi upgrade --feature test
```

Tant que l'environnement `test` n'existe pas, `pixi add --feature` écrit `"*"` comme version : `pixi upgrade` la remplace ensuite par un intervalle de versions. Pour plus de détails : [Multi environment](https://pixi.sh/latest/workspace/multi_environment/).
:::

## Conclusion

Le cadre mis en place ici permet à toute nouvelle personne souhaitant contribuer au projet de facilement être autonome et opérationnel grâce à l'installation d'un environnement de développement sur sa propre machine. La description des tâches possibles permet d'exécuter exactement le même processus que celui que vous avez mis en place et que vous utilisez à chaque changement. Le gain de temps est énorme et ce processus bien structuré et reproductible permet d'éviter le découragement des bonnes volontés.

Nous avons donné quelques exemples d'outils affiliés ou non à des langages de programmation. N'hésitez pas à faire des recherches pour votre langage préféré. Vous devriez trouver votre bonheur.
