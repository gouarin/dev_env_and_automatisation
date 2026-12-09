# pre-commit, formatage et linter

::: tip Objectifs de cette partie
- Utilisation de pre-commit
- Mise en place d'analyse statique et formatage
:::

::: info Notions GitHub Actions abordées
- Définir plusieurs travaux
- Mettre des dépendances entre ces travaux
:::

Vous avez réussi à faire tourner les tests de votre application sur plusieurs OS en vous appuyant sur pixi.

Mais, avez-vous eu la curiosité de regarder le code ? C'est une catastrophe : rien est indenté pareil, les noms des fonctions ne suivent aucune nomenclature. Si nous laissons les choses en l'état, tout le monde va y aller de sa petite touche et vous n'aurez plus jamais envie d'aller y jeter un œil. Heureusement, il y a quelques commentaires.

Voyons voir si pre-commit peut nous aider.

## pre-commit

Nous décidons donc de mettre en place pre-commit pour que le code soit formaté toujours de la même manière.

::: info Avant de commencer
La pull request du chapitre précédent doit être fusionnée. Depuis la racine de votre dépôt, qui reste sur `main`, supprimez le worktree précédent, mettez `main` à jour et créez celui de ce chapitre (voir l'[aide-mémoire](cheat-sheet.md#travailler-dans-un-worktree))

```bash
git worktree remove worktree/first-action
git branch -D first-action
git pull
git worktree add -b add-pre-commit worktree/add-pre-commit
cd worktree/add-pre-commit
```
:::

### Un environnement pour l'analyse du code

pre-commit, et `cppcheck` que nous verrons plus bas, ne servent ni à compiler ni à lancer `splinart-cpp`. Comme pour les tests, nous allons leur créer avec pixi un environnement réservé à l'analyse du code. Ajoutez à votre `pixi.toml`

```toml
[feature.lint.dependencies]
pre-commit = ">=4.7.0,<5"
cppcheck = ">=2.22.0,<3"
```

et la ligne suivante dans la section `[environments]`

```toml
lint = { features = ["lint"], solve-group = "default" }
```

puis lancez `pixi lock` pour mettre à jour `pixi.lock`.

- L'environnement `lint` contient les dépendances du projet et celles de la feature `lint`. Les environnements `default` et `test` restent inchangés.
- Le `solve-group` commun impose les mêmes versions dans tous ces environnements : les outils d'analyse voient exactement les bibliothèques utilisées pour compiler.

::: tip
Vous pouvez obtenir le même résultat en ligne de commande

```bash
pixi add --feature lint pre-commit cppcheck
pixi workspace environment add lint --feature lint --solve-group default
pixi upgrade --feature lint
```

Tant que l'environnement `lint` n'existe pas, `pixi add --feature` écrit `"*"` comme version : `pixi upgrade` remplace ensuite ces `"*"` par des intervalles de versions.
:::

Pour lancer une commande dans cet environnement, il suffit d'ajouter `-e lint`, par exemple `pixi run -e lint pre-commit --version`. Vous pouvez aussi ouvrir un shell dans cet environnement

```bash
pixi shell -e lint
```

N'oubliez pas de commiter les fichiers `pixi.toml` et `pixi.lock` : c'est cet environnement que l'intégration continue va installer.

### Configuration de pre-commit

Ajoutez le fichier `.pre-commit-config.yaml` comme indiqué [ici](../overview/pre-commit.md#pre_commit_target).

Le dernier hook de ce fichier lance [clang-format](https://clang.llvm.org/docs/ClangFormat.html) sur les fichiers `.hpp` et `.cpp`. Il lit ses règles dans un fichier `.clang-format` à la racine du dépôt : copiez celui du répertoire `material/3.pre-commit/required_files`. Vous n'avez pas à ajouter clang-format à `pixi.toml` : pre-commit l'installe lui-même, dans la version fixée par `rev`.

Exécutez l'initialisation des **hooks** à l'aide de la ligne de commande

```bash
pixi run -e lint pre-commit install
```

Les hooks sont communs à tous les worktrees du dépôt, mais ils appellent pre-commit dans l'environnement pixi du worktree où vous les avez installés. Quand ce worktree est supprimé, `git commit` échoue avec le message `` `pre-commit` not found ``. Relancez donc cette commande dans chaque nouveau worktree : les chapitres suivants le font dès leur création.

Exécutez maintenant les vérifications sur l'ensemble des répertoires et regardez les résultats

```bash
pixi run -e lint pre-commit run --all-files
```

Le premier passage échoue : clang-format a réindenté tout le code de `splinart-cpp`. Regardez ce qu'il a changé avec `git diff`, puis relancez la commande : elle passe. Commitez ce code reformaté et poussez les changements.

Nous souhaitons à présent qu'un code mal formaté ne puisse plus arriver sur `main`. Pour cela, ajoutez un travail dans le fichier `ci.yml` qui met en place le pre-commit et qui vérifie que ce qui est modifié vérifie bien les règles établies.

::: tip Conseil
Regardez dans le MarketPlace et il ne sera pas nécessaire pour ce travail de l'exécuter sur plein d'OS : un seul suffit.
:::

Vous devriez avoir maintenant au niveau de GitHub Actions, le processus suivant

![](./figures/ci-yml.png)

Mais est-ce vraiment ça que nous souhaitons ? Est-ce que nous ne préférerions pas que les tests ne soient exécutés que si le code est bien formaté ? Si oui, alors nous aimerions plutôt le processus suivant

<figure id="needs-fig">

![](./figures/ci-yml-2.png)

</figure>

Heureusement, GitHub Actions  permet de dire qu'un travail a besoin que d'autres soient terminés correctement pour être enclenché. En voici la syntaxe

```yaml
jobs:
  pre-commit:
    ...

  tests:
    needs: pre-commit
    ...
```

::: info
Vous pouvez demander que le travail soit effectué même en cas d'échec en [ajoutant une condition](https://docs.github.com/actions/reference/workflows-and-actions/workflow-syntax#example-not-requiring-successful-dependent-jobs). Mais nous ne le ferons pas ici.
:::

Modifiez votre processus pour qu'il ressemble à celui de la [figure ci-dessous](#needs-fig).

## cppcheck

En plus du pre-commit, nous aimerions ajouter une analyse statique de notre code avant de pouvoir exécuter les tests du logiciel `splinart-cpp`. Nous aurions pu mettre `clang-tidy`, mais la vérification peut prendre du temps surtout si la base de code est grande. Nous le garderons donc pour plus tard où nous ferons des tests de nuit.

`cppcheck` est plus limité que `clang-tidy` mais il permet déjà d'enlever un certain nombre de problèmes. Pour qu'il fonctionne, il doit avoir les commandes de compilation que va effectuer CMake. Nous pouvons les obtenir en effectuant la commande suivante

```bash
cmake -S . -B .build -DCMAKE_EXPORT_COMPILE_COMMANDS=ON -DCMAKE_BUILD_TYPE=Debug -DBUILD_EXAMPLES=ON
```

Cette commande va créer un fichier `.build/compile_commands.json`. Il nous suffit à présent de lancer `cppcheck` via la commande

```bash
cppcheck --enable=missingInclude,unusedFunction,warning,style,portability,performance -q --project=.build/compile_commands.json --suppressions-list=.cppcheck 2> cppcheck_err.txt
```

::: info
Le fichier `.cppcheck` est dans le répertoire `material/3.pre-commit/required_files`.
:::

::: warning Important
`cppcheck` est dans l'environnement `lint` : lancez ces commandes avec `pixi run -e lint` ou dans un `pixi shell -e lint`. Le travail de l'intégration continue doit lui aussi installer et utiliser cet environnement.
:::

Écrivez une étape qui exécute ces deux commandes en même temps. Nous lui donnerons le nom de `Configure`.

::: tip Vous aurez besoin de
- [Définir le nom](https://docs.github.com/actions/using-workflows/workflow-syntax-for-github-actions#jobsjob_idname)
- [Définir `run` sur plusieurs lignes](https://docs.github.com/fr/actions/using-workflows/workflow-syntax-for-github-actions#jobsjob_idstepsrun)
- [Activer le shell pixi](https://github.com/marketplace/actions/setup-pixi#custom-shell-wrapper)
- [Installer un autre environnement que `default`](https://github.com/marketplace/actions/setup-pixi#multiple-environments)
:::

Si cette commande écrit dans le fichier `cppcheck_err.txt` alors il y a une erreur. Nous devons donc le vérifier. Ajoutez une étape qui fait la chose suivante

```bash
if [[ -s cppcheck_err.txt ]];
then
    cat cppcheck_err.txt
    exit 1
fi
```

::: info
Le premier passage de `cppcheck` échoue : dans `include/splinart/spline.hpp`, la variable `unused` reçoit une valeur qui n'est jamais utilisée. C'est ce genre d'erreur que l'outil doit trouver. Supprimez la ligne et relancez le travail. Une correction se trouve dans `material/3.pre-commit/solution`.
:::

Vérifiez que tout fonctionne bien en ayant à présent le schéma suivant

![](./figures/ci-yml-3.png)

Faites un `Squash and merge`.
