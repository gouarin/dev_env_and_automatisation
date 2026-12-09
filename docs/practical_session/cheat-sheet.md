# Aide-mémoire git et pixi

Cette page regroupe les commandes dont vous aurez besoin tout au long de la mise en pratique. Gardez-la ouverte dans un onglet.

## git

| Commande | Effet |
| --- | --- |
| `git status` | Fichiers modifiés, ajoutés ou non suivis, et branche courante |
| `git diff` | Modifications pas encore ajoutées au prochain commit |
| `git add <fichier>` | Ajoute un fichier au prochain commit |
| `git commit -m "message"` | Crée le commit |
| `git log --oneline` | Historique résumé, un commit par ligne |
| `git switch -c <branche>` | Crée une branche et s'y place (équivalent de `git checkout -b`) |
| `git switch <branche>` | Change de branche |
| `git push -u origin <branche>` | Pousse une nouvelle branche et la relie à la branche distante |
| `git push` | Pousse les commits suivants de la même branche |
| `git pull` | Récupère et intègre les changements de la branche distante |
| `git fetch --prune` | Met à jour les branches distantes et oublie celles qui ont été supprimées |
| `git restore <fichier>` | Annule les modifications d'un fichier pas encore ajoutées |

## pixi

| Commande | Effet |
| --- | --- |
| `pixi install` | Installe l'environnement par défaut décrit par `pixi.toml` et `pixi.lock` |
| `pixi install -e test` | Installe l'environnement `test` |
| `pixi run <tâche>` | Lance une tâche de l'environnement par défaut, par exemple `pixi run start` |
| `pixi run -e test test` | Lance la tâche `test` dans l'environnement `test` |
| `pixi run -e lint <commande>` | Lance une commande dans l'environnement `lint` |
| `pixi shell -e lint` | Ouvre un shell dans l'environnement `lint` (`exit` pour en sortir) |
| `pixi task list` | Liste les tâches disponibles |
| `pixi add <paquet>` | Ajoute une dépendance à l'environnement par défaut |
| `pixi add --feature lint <paquet>` | Ajoute une dépendance à la feature `lint` |
| `pixi list` | Paquets installés et leurs versions |

`pixi add` met à jour `pixi.toml` et `pixi.lock` : ajoutez toujours les deux fichiers au même commit.

## Travailler dans un worktree

La branche `main` est protégée : chaque changement passe par une branche et une pull request. Plutôt que de changer de branche dans le même répertoire, vous pouvez ouvrir chaque branche dans son propre répertoire, appelé *worktree*. Le répertoire principal du dépôt reste sur `main`, et vous pouvez garder plusieurs branches ouvertes en même temps, par exemple une pull request en attente de relecture pendant que vous commencez la suivante.

Dans la suite, les worktrees sont rangés dans un répertoire `worktree/` à la racine du dépôt local, et la branche s'appelle `add-pre-commit`.

### Une seule fois : ignorer le répertoire `worktree/`

Le répertoire `worktree/` se trouve à l'intérieur du dépôt : il ne doit pas apparaître dans `git status`. Comme il ne concerne que votre machine, ignorez-le localement plutôt que dans `.gitignore`

```bash
echo "worktree/" >> .git/info/exclude
```

### Créer le worktree

Depuis la racine du dépôt, qui reste sur `main`, mettez `main` à jour puis créez le worktree

```bash
git pull
git worktree add -b add-pre-commit worktree/add-pre-commit
cd worktree/add-pre-commit
```

La commande crée la branche `add-pre-commit` à partir de `main` et la place dans le répertoire `worktree/add-pre-commit`. `git worktree list` affiche les worktrees ouverts.

::: info
Chaque worktree a son propre environnement pixi (`.pixi/`) et son propre répertoire de compilation (`.build/`). La première commande `pixi run` du worktree réinstalle l'environnement ; les paquets déjà téléchargés viennent du cache, c'est donc rapide.

Les hooks pre-commit sont communs à tous les worktrees, mais ils appellent pre-commit dans l'environnement pixi du worktree où ils ont été installés. Une fois l'environnement `lint` en place, relancez `pixi run -e lint pre-commit install` dans chaque nouveau worktree : sinon, après la suppression de l'ancien, `git commit` échoue avec `` `pre-commit` not found ``.
:::

### Travailler et pousser

Dans le worktree, on travaille comme d'habitude

```bash
pixi run -e test test
git add .pre-commit-config.yaml pixi.toml pixi.lock
git commit -m "ci: add pre-commit"
git push -u origin add-pre-commit
```

GitHub affiche alors un lien pour ouvrir la pull request. Les commits suivants de la même branche se poussent avec `git push`.

### Effacer le worktree après la fusion

Une fois la pull request fusionnée, revenez à la racine du dépôt, supprimez le worktree et la branche locale, puis mettez `main` à jour

```bash
cd ../..
git worktree remove worktree/add-pre-commit
git branch -D add-pre-commit
git pull
git fetch --prune
```

- `git worktree remove` refuse de supprimer un worktree qui contient des modifications non commitées.
- Il faut `-D` (et non `-d`) pour supprimer la branche : avec un *squash merge*, ses commits ne sont pas dans `main`, git la croit donc non fusionnée.
- `git pull` récupère le commit de la pull request fusionnée, et `git fetch --prune` oublie la branche distante supprimée par GitHub.

::: warning
Une branche ne peut être ouverte que dans un seul worktree à la fois. Ne travaillez pas dans le répertoire principal : il sert seulement à suivre `main` et à créer les worktrees.
:::
