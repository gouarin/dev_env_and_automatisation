# Plan de la formation

Ce plan sert de cahier des charges pour les slides (`slides/jour-1`, `slides/jour-2`). Le contenu détaillé reste dans le cours (`docs/`) : les slides introduisent, situent et préviennent, les participants lisent le cours pour faire.

## Principes

- **Deux jours**, de 9h30 à 17h30, déjeuner de 12h30 à 14h00, une pause de 15 min le matin et une l'après-midi.
- **Public** : des personnes qui utilisent git au quotidien mais peu GitHub (pull requests, Actions, réglages du dépôt), et pas forcément le C++. Le code C++ de `splinart-cpp` est un support : on ne l'écrit pas, on construit le cadre autour.
- **Autonomie** : les participants suivent le cours en ligne à leur rythme. Il n'y a pas d'atelier sur leur propre projet ; la conclusion leur donne de quoi le faire seuls.
- **Le message de fond** : chaque outil remplit un rôle (environnement, formatage, analyse statique, tests, documentation, intégration continue, version, paquet). Le rôle ne dépend pas du langage, seul le nom de l'outil change.
- **Installation sur place**, au début du jour 1.

## Emploi du temps

### Jour 1

| Horaire | Contenu | Deck |
|---|---|---|
| 9h30–9h45 | Accueil, objectifs, déroulé des deux jours | `jour-1/00-accueil` |
| 9h45–10h15 | Installation : checklist et vérification commune | `jour-1/01-installation` |
| 10h15–10h40 | Figure du processus, « un rôle, plusieurs outils » | `jour-1/02-processus` |
| 10h40–10h55 | Pause | |
| 10h55–12h10 | Tour d'horizon, avec les démos pixi et GitHub | `jour-1/03-tour-d-horizon` |
| 12h10–12h30 et 14h00–15h00 | **Initialisation** (1h20) | `jour-1/10-initialisation` |
| 15h00–16h00 | **Première action** (1h) | `jour-1/11-premiere-action` |
| 16h00–16h15 | Pause | |
| 16h15–17h30 | **pre-commit et cppcheck** (1h15, suite le jour 2) | `jour-1/12-pre-commit` |

### Jour 2

| Horaire | Contenu | Deck |
|---|---|---|
| 9h30–9h40 | Retour sur le jour 1 : où en est chacun, la figure jusqu'à la CI | `jour-2/00-retour` |
| 9h40–10h10 | Fin de **pre-commit** (1h45 au total) | |
| 10h10–11h00 et 11h15–11h55 | **Documentation** (1h30) | `jour-2/10-documentation` |
| 11h00–11h15 | Pause | |
| 11h55–12h30 et 14h00–14h40 | **Travaux longs** (1h15), facultatifs en cas de retard | `jour-2/11-travaux-longs` |
| 14h40–15h45 et 16h00–17h05 | **Version et packaging** (2h10, compte anaconda.org compris) | `jour-2/12-packaging` |
| 15h45–16h00 | Pause | |
| 17h05–17h30 | Conclusion, « Pour votre projet », tour de table | `jour-2/90-conclusion` |

Une étape peut être coupée par une pause, le déjeuner ou la nuit : les participants reprennent là où ils en sont dans le cours.

## Rythme et rattrapage

- **Points de synchronisation.** L'introduction d'une étape est présentée à tout le groupe quand la majorité a fini l'étape précédente, même si l'horaire prévu n'est pas atteint ou est dépassé de quelques minutes.
- **Rattrapage.** Un participant en retard repart de la correction de l'étape précédente dans `material/`, puis refait les réglages GitHub que les fichiers ne portent pas. La dernière slide de chaque introduction rappelle les deux.

| Étape | Correction | Réglages GitHub à refaire |
|---|---|---|
| Initialisation | `material/1.pixi/solution` (et `material/0.initialization/required_files`) | dépôt `splinart-cpp` créé, branche `main` protégée, squash merge configuré |
| Première action | `material/2.first-action/solution` | aucun |
| pre-commit | `material/3.pre-commit/solution` | aucun, puis `pixi run -e lint pre-commit install` en local |
| Documentation | `material/4.documentation/solution` | `Settings > Pages > Source : GitHub Actions` |
| Travaux longs | `material/5.long-run/solution` | aucun |
| Packaging | `material/6.packaging/solution` | release `v0.0.1`, jeton `RELEASE_PLEASE`, droit de GitHub Actions à créer des pull requests, jeton `ANACONDA_TOKEN` |

- **Étape facultative.** Si le groupe a plus de 45 min de retard au début du jour 2, les travaux longs deviennent facultatifs : on présente quand même leur introduction (pourquoi, pièges), puis on passe au packaging. Les 1h15 libérées servent de tampon. Le packaging ne dépend pas des travaux longs.

## La figure du processus

Elle reprend l'idée de la figure de [python-packaging-2023](https://github.com/gouarin/python-packaging-2023/tree/main/slides/public/figures/process) : le schéma se construit étape par étape, de l'idée d'un développeur jusqu'aux contributions extérieures. Elle est redessinée pour ne dépendre d'aucun langage et pour suivre les parties de la formation.

### Étapes

| # | Ce qui apparaît | Partie de la formation |
|---|---|---|
| 0 | Une idée, un développeur | Accueil |
| 1 | L'environnement de développement | Environnement (pixi), initialisation |
| 2 | Les outils locaux : formatage, analyse statique, tests, documentation | pre-commit (tour d'horizon) |
| 3 | pre-commit, qui les applique avant chaque commit | pre-commit |
| 4 | Le dépôt GitHub : branche protégée, pull requests, commits conventionnels | Configurer son dépôt |
| 5 | L'intégration continue, qui relance les vérifications | GitHub Actions, première action, pre-commit |
| 6 | La documentation publiée | Documentation |
| 7 | La version et le paquet | Travaux longs (vérifications de nuit, rattachées à la CI), packaging |
| 8 | Les utilisateurs | Communication |
| 9 | Les contributeurs extérieurs, qui reviennent par les issues et les pull requests | Communication |

### Réalisation

- Un seul SVG dans un composant Vue (`ProcessFigure`), partagé par les deux decks. Chaque groupe d'éléments apparaît avec `v-click`.
- Icônes génériques avec un libellé de rôle (« formatage », « tests », « paquet »…), sans logo d'outil ni de langage.
- Police et couleurs du site (police à empattements de hands-on-harness), lisible en thème clair et sombre.
- Une prop `step` fige la figure à une étape et met cette étape en évidence : elle ouvre chaque introduction d'étape pratique pour situer où l'on est. La figure revient complète à la conclusion.

### « Un rôle, plusieurs outils »

La slide qui suit la figure. Une ligne par rôle, une colonne par langage. La colonne C++ est celle de la formation.

| Rôle | C++ (la formation) | Python | Rust | Fortran |
|---|---|---|---|---|
| Environnement | pixi | pixi, uv | pixi, cargo | pixi |
| Formatage | clang-format | ruff format, black | rustfmt | fprettify |
| Analyse statique | cppcheck, clang-tidy | ruff, mypy | clippy | fortitude (à vérifier) |
| Tests | googletest | pytest | cargo test | test-drive, pFUnit |
| Documentation | Sphinx, Doxygen, Breathe | Sphinx, MkDocs | rustdoc | FORD |
| Vérification avant commit | pre-commit | pre-commit | pre-commit | pre-commit |
| Intégration continue | GitHub Actions | GitHub Actions | GitHub Actions | GitHub Actions |
| Version et changelog | release-please | release-please | release-please | release-please |
| Paquet | conda (rattler-build) | conda, PyPI | conda, crates.io | conda |

Le message à faire passer : la moitié basse du tableau est identique pour tous les langages, et c'est elle qu'on passe le plus de temps à mettre en place.

## Gabarit d'une introduction d'étape pratique

Durée : 10 min environ, 3 à 4 slides plus la figure.

1. **La figure**, figée à l'étape en cours.
2. **Pourquoi** : le problème que l'étape évite, dans la vie d'un projet.
3. **Ce qu'on met en place** : le résultat attendu à la fin de l'étape (un schéma de workflow quand il y en a un), et le chapitre du cours à suivre.
4. **Les pièges** : les points où l'on perd du temps, pour les annoncer avant qu'ils arrivent.
5. **Au-delà du C++** : ce qui change dans un autre langage, et ce qui ne change pas. Avec le rappel de rattrapage (correction et réglages GitHub).

Chaque slide porte des notes de présentation : minutage, ce qu'il faut dire, ce qu'il faut montrer.

## Jour 1

### Accueil (15 min)

- Qui je suis, qui vous êtes (tour de table court).
- Les objectifs : le cadre d'un projet open source et son automatisation, avec un exemple en C++ mais des outils indépendants du langage.
- Le déroulé des deux jours, le principe de l'autonomie et des points de synchronisation.
- Le site du cours et le lien vers les slides.

### Installation (30 min)

Une slide de checklist, puis une vérification commune.

- Un compte GitHub, connecté dans le navigateur.
- git configuré (`user.name`, `user.email`) et capable de pousser sur GitHub (SSH ou HTTPS avec jeton).
- pixi installé : `pixi --version`.
- Le dépôt du cours cloné : `git clone https://github.com/gouarin/dev_env_and_automatisation`.
- Sous Windows : le compilateur C++ de conda-forge (`cxx-compiler`) s'appuie sur les outils de compilation Visual Studio, qui doivent être installés à part (à vérifier avant la formation, c'est l'installation la plus longue).
- Vérification : copier `material/1.pixi/solution` dans un dossier temporaire avec les fichiers de `material/0.initialization/required_files`, puis `pixi run test`. Le premier lancement télécharge OpenCV et le compilateur : le lancer tout de suite, il tourne pendant la figure et le tour d'horizon.

Le compte anaconda.org se crée au début du packaging, le jour 2.

### Figure du processus (25 min)

- La figure, étape par étape (0 à 9), en racontant la vie d'un projet : une idée, un code qui marche chez soi, puis l'arrivée des autres (collègues, utilisateurs, contributeurs) et ce qu'il faut pour que le projet tienne.
- Pourquoi un cadre : les tâches répétitives et les erreurs humaines, le temps des mainteneurs, la confiance des utilisateurs, l'accueil des contributeurs.
- « Un rôle, plusieurs outils ».
- Ce que la formation couvre de la figure, et dans quel ordre.

### Tour d'horizon (1h15)

Dans l'ordre de la figure. Le site suit le même ordre.

1. **Environnement de développement** (20 min, avec la démo pixi)
   - Le problème : « ça marche chez moi », les dépendances système, les versions qui dérivent.
   - Les familles d'outils : gestionnaires de paquets d'un langage, conda et pixi, spack, guix, nix.
   - pixi : un fichier `pixi.toml`, un `pixi.lock` pour reproduire, des tâches pour ne plus retenir les commandes, plusieurs environnements.
   - Démo (5 min) : `pixi init`, `pixi add`, `pixi run`, montrer le `pixi.lock`.
2. **Faciliter l'ajout de code** (15 min)
   - Le formatage : ne plus en discuter en revue.
   - L'analyse statique : trouver les erreurs avant l'exécution, à des coûts différents (rapide à chaque pull request, longue la nuit).
   - pre-commit : un seul fichier de configuration, des hooks pour tous les langages, la même vérification en local et en CI.
3. **Configurer son dépôt GitHub** (15 min, avec la démo GitHub)
   - Protéger la branche principale : tout passe par une pull request.
   - Garder un historique propre : le squash merge, le titre de la pull request comme message.
   - Les commits conventionnels : `feat`, `fix`… et pourquoi ils serviront à générer le changelog et la version.
   - Démo (5 min) : la règle de protection de branche, le réglage du squash merge, l'onglet Actions.
4. **GitHub Actions** (15 min)
   - Workflow, travail, étape ; les événements déclencheurs ; les runners Linux, macOS, Windows.
   - Le MarketPlace : ne pas réécrire ce qui existe (checkout, setup-pixi).
   - Les équivalents : GitLab CI, et `act` pour lancer un workflow en local.
5. **La communication** (10 min)
   - Les questions qu'un utilisateur se pose : qui a le droit de l'utiliser (licence), que fait-il (readme), comment l'installer, comment s'en servir (documentation).
   - Les questions d'un contributeur : où poser une question, comment signaler un problème (templates d'issues), comment contribuer (`CONTRIBUTING.md`), quelles règles de conduite.
   - Ce n'est pas automatisable, mais c'est ce qui fait venir et rester les autres.

### Initialisation (1h20)

- **Figure** : étapes 1 et 4.
- **Pourquoi** : partir d'un code qui compile chez son auteur et le rendre reproductible chez tout le monde, sur trois OS, avant même d'écrire la CI.
- **Ce qu'on met en place** : un dépôt `splinart-cpp` sur GitHub avec la branche `main` protégée ; un `pixi.toml` avec les dépendances et les tâches `configure`, `build`, `start`, `configure_test`, `build_test`, `test` ; `pixi run test` qui passe.
- **Pièges**
  - Copier `material/0.initialization/required_files` **en dehors** du dépôt du cours, sinon on crée un dépôt git dans un dépôt git.
  - Ajouter les plateformes (`pixi workspace platform add linux-64 osx-arm64 win-64`) avant d'aller plus loin : la CI tournera sur les trois OS et le `pixi.lock` doit les couvrir.
  - Le premier `pixi install` est long (OpenCV, compilateur) : le lancer tôt.
  - Les tâches s'enchaînent avec `depends-on` ; tout construit dans `.build`.
  - Sans écran (machine distante, WSL sans affichage), `pixi run start` ne peut pas ouvrir de fenêtre : utiliser `--seed 42 --output cercle.png`.
  - Le test `image.same_as_reference` compare une image pixel par pixel : il est là pour attraper toute modification du dessin.
  - Protéger `main` dès maintenant : toutes les étapes suivantes passent par une pull request.
  - Commiter `pixi.toml` **et** `pixi.lock`.
- **Au-delà du C++** : la démarche est la même partout (décrire les dépendances, verrouiller les versions, nommer les commandes). En Python, les tâches seraient `pytest` ou `python -m build` ; en Rust, cargo fait une partie du travail, pixi apporte les dépendances système.

### Première action (1h)

- **Figure** : étape 5.
- **Pourquoi** : « ça passe chez moi » ne suffit pas ; on veut la preuve, à chaque pull request et sur chaque OS, que le projet compile et que les tests passent.
- **Ce qu'on met en place** : `.github/workflows/ci.yml`, déclenché sur `pull_request`, qui installe pixi et lance `pixi run test` sur Linux, macOS et Windows avec une matrice.
- **Pièges**
  - Le workflow ne se déclenche que sur une pull request : pousser la branche ne suffit pas, il faut ouvrir la pull request.
  - Le premier échec (`pixi: command not found`) est voulu : il faut chercher l'action `setup-pixi` dans le MarketPlace.
  - `setup-pixi` installe l'environnement depuis le `pixi.lock` : un `pixi.toml` modifié sans `pixi lock` fait échouer la CI.
  - Dans une matrice, les versions numériques se mettent entre guillemets (`"3.10"` devient `3.1` sinon).
  - macOS et Windows sont plus lents à démarrer et à installer : activer `cache: true`.
  - Fusionner avec `Squash and merge`.
- **Au-delà du C++** : le workflow ne contient que `pixi run test`. Pour un projet Python ou Rust, seule la tâche change ; la matrice, les déclencheurs et `setup-pixi` restent identiques.

### pre-commit et cppcheck (1h15 le jour 1, 30 min le jour 2)

- **Figure** : étapes 2, 3 et 5.
- **Pourquoi** : le code de `splinart-cpp` est mal formaté et ne suit aucune convention. Si on ne fixe pas de règles, chaque contributeur ajoute les siennes. On veut des règles vérifiées par une machine, en local avant le commit et en CI pour ceux qui n'ont pas installé les hooks.
- **Ce qu'on met en place** : un environnement pixi `lint` (pre-commit, cppcheck) ; `.pre-commit-config.yaml` et `.clang-format` ; dans `ci.yml`, un travail `pre-commit` et un travail `cppcheck` dont dépendent les tests (`needs`).
- **Pièges**
  - Les outils d'analyse vont dans un environnement à part (`lint`, avec `solve-group = "default"`), pas dans celui du projet. En CI, il faut demander cet environnement à `setup-pixi` (`environments: lint`) et lancer les commandes avec `pixi run -e lint`.
  - `pre-commit install` est à faire dans chaque clone : sans lui, les hooks ne tournent pas en local.
  - Le premier `pre-commit run --all-files` reformate les fichiers et « échoue » : c'est normal, il faut ajouter les fichiers modifiés et commiter.
  - Le hook `no-commit-to-branch` interdit de commiter sur `main` : toujours travailler sur une branche.
  - cppcheck a besoin de `compile_commands.json` : il faut configurer CMake avant.
  - Le premier passage de cppcheck échoue (une variable `unused` dans `spline.hpp`) : c'est voulu.
  - `needs` prend le nom du travail, pas son titre.
- **Au-delà du C++** : pre-commit est le même outil pour tous les langages, seuls les hooks changent (ruff pour Python, rustfmt et clippy pour Rust). Le schéma « vérifications rapides, puis tests » vaut pour tout projet.

### Bilan du jour 1

Pas de créneau dédié : 5 min en fin de pre-commit, à 17h25, pour dire où reprendre le lendemain.

## Jour 2

### Retour sur le jour 1 (10 min)

- La figure jusqu'à l'étape 5 : ce qui est en place.
- Où en est chacun ; ceux qui n'ont pas fini pre-commit le finissent jusqu'à 10h10, les autres peuvent commencer à lire le chapitre documentation.
- Décider si les travaux longs restent au programme (plus de 45 min de retard : facultatifs).

### Documentation (1h30)

- **Figure** : étape 6.
- **Pourquoi** : une documentation qui n'est pas construite automatiquement finit par ne plus correspondre au code. On veut qu'elle soit reconstruite à chaque changement et publiée à une adresse unique, celle du dépôt de référence.
- **Ce qu'on met en place** : un environnement pixi `doc` (Sphinx, Doxygen, Breathe) ; `doc.yml` qui construit la documentation, la dépose comme artifact et la publie sur GitHub Pages depuis `main` uniquement.
- **Pièges**
  - L'environnement `doc` n'a pas besoin du compilateur : `no-default-feature = true`.
  - Régler `Settings > Pages > Source` sur `GitHub Actions` avant le premier déploiement.
  - Le déploiement a besoin de permissions (`pages: write`, `id-token: write`) et de l'environnement `github-pages`.
  - Par défaut, l'environnement `github-pages` n'accepte que les déploiements depuis la branche principale : le déploiement échoue sur une branche de pull request tant que la condition `github.ref == 'refs/heads/main'` n'est pas ajoutée (à vérifier sur un dépôt neuf).
  - `needs: build` doit reprendre le nom de votre travail de construction.
  - Les quatre questions du cours (déclenchement, forks, branche, `ci.yml` relancé pour rien) sont le cœur de l'étape : `on` (`branches`, `paths`, `paths-ignore`, `workflow_dispatch`) et `if` (`github.repository`, `github.ref`).
  - Dans `if: github.repository == '...'`, mettre son propre login.
- **Au-delà du C++** : la chaîne Sphinx + Doxygen + Breathe est propre au C++. En Python, Sphinx ou MkDocs ; en Rust, rustdoc. Le workflow (construire, déposer l'artifact, publier depuis `main`, ignorer les forks) reste le même.

### Travaux longs (1h15, facultatifs en cas de retard)

- **Figure** : étape 5, côté vérifications de nuit.
- **Pourquoi** : certaines vérifications sont trop longues pour qu'un contributeur les attende à chaque pull request (ici clang-tidy). On les lance la nuit, et seulement si la branche principale a changé.
- **Ce qu'on met en place** : `long_run.yml`, déclenché par `schedule` (cron) ; un travail qui compte les commits des dernières 24 h et l'expose en sortie ; un travail clang-tidy qui ne tourne que si ce nombre est positif.
- **Pièges**
  - `schedule` ne tourne que sur la branche par défaut, en heure UTC, et souvent avec du retard : pour tester, déclencher aussi sur `pull_request` (c'est ce que fait la correction).
  - Un workflow `schedule` est désactivé après 60 jours sans activité sur un dépôt public.
  - La sortie d'un travail se déclare à deux endroits : `>> "$GITHUB_OUTPUT"` dans l'étape (avec un `id`) et `outputs` au niveau du travail.
  - clang-tidy a besoin de `clang` (pour les en-têtes du compilateur), de `compdb` (pour les fichiers d'en-tête, pris sur PyPI) et de `-extra-arg=-isystem$CONDA_PREFIX/include`.
  - Le fichier `.clang-tidy` est dans `material/5.long-run/required_files`.
  - Le premier passage échoue (par exemple `drawPiXel`) : corriger jusqu'à ce qu'il passe.
- **Au-delà du C++** : le cron, les sorties de travaux et les conditions sont les mêmes pour tout langage ; les tests longs peuvent être des tests de performance, des cas de validation numériques, une analyse de type complète (mypy strict).

### Version et packaging (2h10)

- **Figure** : étape 7.
- **Pourquoi** : publier une version à la main est long et source d'erreurs (oublier le changelog, le tag, le numéro). On veut qu'une version se décide en un clic et que le paquet suive tout seul.
- **Ce qu'on met en place** : la vérification du titre des pull requests ; release-please, qui calcule la version (semver) et le changelog à partir des commits conventionnels ; une recette rattler-build et `conda.yml`, qui construit le paquet sur les trois OS et le dépose sur anaconda.org à chaque release.
- **Pièges**
  - Créer le compte anaconda.org au début de l'étape (validation par e-mail).
  - Le changelog est construit à partir des messages des commits de `main` : avec le squash merge, c'est le titre de la pull request qui compte, d'où sa vérification.
  - Vérifier le titre avec `pull_request`, pas `pull_request_target` (droits d'écriture et secrets exposés aux forks).
  - Il faut amorcer : `version.txt` à `0.0.1` et une release `v0.0.1` créée à la main.
  - La clé `packages` de `release-please-config.json` est indispensable : sans elle, release-please ne fait rien et ne signale rien.
  - release-please se lance deux fois : la première ouvre la pull request de version, la seconde crée la release.
  - Les événements créés avec `GITHUB_TOKEN` ne déclenchent pas d'autres workflows : il faut un jeton personnel *fine-grained* (`Contents` et `Pull requests` en lecture-écriture), dans le secret `RELEASE_PLEASE`, sinon `conda.yml` ne se déclenche jamais.
  - Autoriser GitHub Actions à créer des pull requests (`Settings > Actions > General`).
  - En local, garder `conda-forge` en premier dans les channels et ajouter le sien après.
  - Reconstruire la même version : supprimer le répertoire `output` d'abord.
  - Remplacer `votre_compte` et le nom du secret `ANACONDA_TOKEN` par les siens.
- **Au-delà du C++** : release-please et les commits conventionnels ne dépendent pas du langage. Le paquet, si : la même recette conda sert pour tout langage, PyPI pour Python, crates.io pour Rust, et pour la diffusion réelle on vise conda-forge plutôt qu'un channel personnel.

### Conclusion (25 min)

- La figure complète : ce que chacun a mis en place.
- **Pour votre projet** : la checklist dans l'ordre de la figure, avec pour chaque point le rôle et des outils dans plusieurs langages.
  1. Décrire l'environnement (pixi) et nommer les commandes.
  2. Protéger la branche principale, squash merge, commits conventionnels.
  3. pre-commit avec un formateur et une analyse statique rapide.
  4. Une CI qui relance pre-commit et les tests sur les OS visés.
  5. La documentation construite et publiée par la CI.
  6. Les vérifications longues la nuit.
  7. release-please, puis un paquet.
  8. Licence, readme, `CONTRIBUTING.md`, templates d'issues, code de conduite.
- Ce qui n'a pas été couvert : GitLab CI, PyPI, conda-forge, la couverture de code.
- Tour de table et retours sur cette première édition.
- Le lien vers le site et vers les issues du cours.

## Organisation des slides

- `slides/jour-1/slides.md` et `slides/jour-2/slides.md` importent un fichier par section (`src: ./pages/10-initialisation.md`).
- `routerMode: hash` dans les deux decks (voir `test_slides_router_mode_hash`).
- `ProcessFigure` est partagé par les deux decks (addon local ou dossier de composants commun, à choisir à l'implémentation).
- Le deck `slides/overview` est remplacé, et le menu « Slides » du site pointe vers les deux jours.
- La sidebar du site suit l'ordre de la figure pour le tour d'horizon : environnement, faciliter l'ajout de code, configurer son dépôt, GitHub Actions, communication.
