# Plan de la formation

Ce plan sert de cahier des charges pour les slides (`slides/jour-1`, `slides/jour-2`). Le contenu détaillé reste dans le cours (`docs/`) : les slides introduisent, situent et préviennent, les participants lisent le cours pour faire.

## Principes

- **Deux jours**, de 9h30 à 17h30, déjeuner de 12h30 à 14h00, une pause de 15 min le matin et une l'après-midi.
- **Public** : des personnes qui utilisent git au quotidien mais peu GitHub (pull requests, Actions, réglages du dépôt), et pas forcément le C++. Le code C++ de `splinart-cpp` est un support : on ne l'écrit pas, on construit le cadre autour.
- **Autonomie** : les participants suivent le cours en ligne à leur rythme. Il n'y a pas d'atelier sur leur propre projet ; la conclusion leur donne de quoi le faire seuls.
- **Le message de fond** : chaque outil remplit un rôle (environnement, formatage, analyse statique, tests, documentation, intégration continue, version, paquet). Le rôle ne dépend pas du langage, seul le nom de l'outil change.
- **Installation sur place**, au début du jour 1.
- **Alignement** : chaque introduction pratique renvoie explicitement au chapitre correspondant de `docs/`. Les slides donnent les notions, le résultat attendu et les pièges ; les commandes et les fichiers complets restent dans le cours et dans `material/`.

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
| 9h40–10h10 | Fin de **pre-commit** (1h45 au total) | `jour-2/01-fin-pre-commit` |
| 10h10–11h00 et 11h15–11h55 | **Documentation** (1h30) | `jour-2/10-documentation` |
| 11h00–11h15 | Pause | |
| 11h55–12h30 et 14h00–14h40 | **Travaux longs** (1h15), facultatifs en cas de retard | `jour-2/11-travaux-longs` |
| 14h40–15h45 | **Versions et release-please** (1h05, compte anaconda.org créé en début de séance) | `jour-2/12-versions` |
| 15h45–16h00 | Pause | |
| 16h00–17h05 | **Construction et publication du paquet conda** (1h05) | `jour-2/13-packaging` |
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
| Versions | `material/6.packaging/solution` | release `v0.0.1`, jeton `RELEASE_PLEASE`, droit de GitHub Actions à créer des pull requests ; au moins un commit `feat` ou `fix` depuis `v0.0.1` pour tester release-please |
| Paquet conda | `material/6.packaging/solution` | prérequis de la ligne Versions, compte anaconda.org et jeton `ANACONDA_TOKEN` ; un nouveau commit `feat` ou `fix` après la dernière release pour tester la publication |
| Bonus : readme et templates | `material/7.readme-templates/solution` | aucun ; les templates ne sont actifs qu'une fois fusionnés sur `main` |
| Bonus : le cadre et les agents | [gouarin/splinart-cpp#76](https://github.com/gouarin/splinart-cpp/pull/76) | checks `no-agent-signature` et CI exigés par la protection de `main`, sans contournement |

- **Chapitre bonus.** `docs/practical_session/readme-templates.md` (readme, badges, formulaires d'issues, template de pull request) n'a pas de créneau. Il occupe ceux qui finissent le packaging en avance ; les autres le feront après l'atelier. Son introduction (`jour-2/14-readme-templates`) n'est présentée que si une partie du groupe y arrive avant la conclusion.
- **Second chapitre bonus.** `docs/practical_session/agents.md` (le cadre et les agents de code) n'a pas de créneau non plus. Il commence par le fonctionnement d'un agent et par un exemple de demande. Il distingue ensuite consigne, retour local et garanti, avant d'appliquer le modèle `gouarin/dev-framework-with-ai` à `splinart-cpp`. La démonstration vidéo dure 3 min 10. Les diapositives (`jour-2/15-agents`) peuvent se réduire à cette vidéo, juste avant la conclusion.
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
| 7 | La version et le paquet | Packaging |
| 8 | Les utilisateurs | Communication |
| 9 | Les contributeurs extérieurs, qui reviennent par les issues et les pull requests | Communication |

### Réalisation

- Un seul SVG dans un composant Vue (`ProcessFigure`), partagé par les deux decks. Chaque groupe d'éléments apparaît avec `v-click`.
- Icônes génériques avec un libellé de rôle (« formatage », « tests », « paquet »…), sans logo d'outil ni de langage.
- Charte commune aux deux decks : le thème local `slides/theme` (Source Serif 4 pour les titres, Source Sans 3 pour le texte, Source Code Pro pour le code, polices embarquées), lisible en thème clair et sombre.
- Une prop `step` fige la figure à une étape et met cette étape en évidence : elle ouvre chaque introduction d'étape pratique pour situer où l'on est. La figure revient complète à la conclusion.

### « Un rôle, plusieurs outils »

La slide qui suit la figure. Une ligne par rôle, une colonne par langage. La colonne C++ est celle de la formation.

| Rôle | C++ (la formation) | Python | Rust | Fortran |
|---|---|---|---|---|
| Environnement | pixi | pixi, uv | pixi, cargo | pixi |
| Formatage | clang-format | ruff format, black | rustfmt | fprettify |
| Analyse statique | cppcheck, clang-tidy | ruff, mypy | clippy | fortitude |
| Tests | googletest | pytest | cargo test | test-drive, pFUnit |
| Documentation | Sphinx, Doxygen, Breathe | Sphinx, MkDocs | rustdoc | FORD |
| Vérification avant commit | pre-commit | pre-commit | pre-commit | pre-commit |
| Intégration continue | GitHub Actions | GitHub Actions | GitHub Actions | GitHub Actions |
| Version et changelog | release-please | release-please | release-please | release-please |
| Paquet | conda (rattler-build) | conda, PyPI | conda, crates.io | conda |

Le message à faire passer : la moitié basse du tableau est identique pour tous les langages, et c'est elle qu'on passe le plus de temps à mettre en place.

## Gabarit d'une introduction d'étape pratique

Durée : 15 min environ, 5 à 7 slides au total. Le temps restant est consacré à la lecture du chapitre et à la mise en pratique en autonomie. Le packaging fait exception : il comporte deux introductions de 15 min, l'une sur les versions à 14h40 et l'autre sur le paquet à 16h00.

1. **La figure**, figée à l'étape en cours.
2. **Pourquoi** : le problème que l'étape évite, dans la vie d'un projet.
3. **Ce qu'on met en place** : le résultat attendu à la fin de l'étape (un schéma de workflow quand il y en a un), et le chapitre du cours à suivre.
4. **Les pièges** : les points où l'on perd du temps, pour les annoncer avant qu'ils arrivent.
5. **Au-delà du C++ et rattrapage** : ce qui change dans un autre langage, ce qui ne change pas, le chapitre à suivre, la correction et les réglages GitHub à refaire.

Chaque slide porte des notes de présentation : minutage, ce qu'il faut dire, ce qu'il faut montrer. Les exemples de code restent courts et servent à expliquer une notion ; on ne recopie pas les corrections complètes dans les decks.

## Jour 1

### Accueil (15 min)

**Cours : `docs/index.md`.**

- Qui je suis, qui vous êtes (tour de table court).
- Les objectifs du cours : améliorer et sécuriser le processus de développement, diffuser son travail de manière semi-automatique, comprendre GitHub Actions et devenir autonome sur ses propres workflows.
- Le cadre d'un projet open source et son automatisation, avec un exemple en C++ mais des outils indépendants du langage.
- Le déroulé des deux jours, le principe de l'autonomie et des points de synchronisation.
- Le site du cours et le lien vers les slides.

### Installation (30 min)

**Cours : installation de pixi dans `docs/overview/environment.md#pixi`, prérequis dans `docs/practical_session/initialisation.md`.**

Une slide de checklist, puis une vérification commune.

- Un compte GitHub, connecté dans le navigateur.
- git configuré (`user.name`, `user.email`) et capable de pousser sur GitHub (SSH ou HTTPS avec jeton).
- pixi installé : `pixi --version`.
- Le dépôt du cours cloné : `git clone https://github.com/gouarin/dev_env_and_automatisation`.
- Sous Windows : le compilateur C++ de conda-forge (`cxx-compiler`) s'appuie sur les outils de compilation Visual Studio, qui doivent être installés à part (à vérifier avant la formation, c'est l'installation la plus longue).
- Vérification : copier `material/1.pixi/solution` dans un dossier temporaire avec les fichiers de `material/0.initialization/required_files`, puis `pixi run test`. Le premier lancement télécharge OpenCV et le compilateur : le lancer tout de suite, il tourne pendant la figure et le tour d'horizon.

Le compte anaconda.org se crée à 14h40 le jour 2, au début de la séquence version et packaging, pour laisser passer sa validation avant la construction du paquet à 16h00.

### Figure du processus (25 min)

- La figure, étape par étape (0 à 9), en racontant la vie d'un projet : une idée, un code qui marche chez soi, puis l'arrivée des autres (collègues, utilisateurs, contributeurs) et ce qu'il faut pour que le projet tienne.
- Pourquoi un cadre : les tâches répétitives et les erreurs humaines, le temps des mainteneurs, la confiance des utilisateurs, l'accueil des contributeurs.
- « Un rôle, plusieurs outils ».
- Ce que la formation couvre de la figure, et dans quel ordre.

### Tour d'horizon (1h15)

Dans l'ordre retenu pour la figure et la future sidebar du site. Les trois approfondissements marqués « si le temps le permet » sont sacrifiés en priorité si les démos ou les questions débordent.

1. **Environnement de développement** (20 min, avec la démo pixi) - cours : `docs/overview/environment.md`
   - Le problème : « ça marche chez moi », les dépendances système, les versions qui dérivent et le temps perdu par un nouveau contributeur.
   - Les familles d'outils : gestionnaires de paquets d'un langage, conda et pixi, Spack, puis Nix et Guix. Distinguer le verrouillage des versions de la reproductibilité complète à partir des recettes de compilation.
   - pixi : un fichier `pixi.toml`, un `pixi.lock`, des plateformes, des tâches et plusieurs environnements. Montrer la différence entre `pixi run` et `pixi shell`.
   - Démo (5 min) : reprendre le fil du cours avec `pixi init test-pixi`, `pixi add cxx-compiler cmake ninja`, une tâche `configure`, puis `pixi run configure`. Montrer `pixi.toml` et `pixi.lock`, pas seulement les commandes.
2. **Faciliter l'ajout de code** (15 min) - cours : `docs/overview/pre-commit.md`
   - Le formatage : ne plus en discuter en revue. Utiliser le petit exemple `Func` du cours pour montrer l'avant/après.
   - L'analyse statique : sur ce même exemple, distinguer le problème de nommage, la boucle infinie et l'erreur de compilation que le formatage ne corrige pas. Annoncer cppcheck pour les vérifications rapides et clang-tidy pour les travaux longs.
   - pre-commit : un seul fichier de configuration, des hooks pour tous les langages, la même vérification en local et en CI. Citer quelques hooks génériques du cours (`check-yaml`, `end-of-file-fixer`, `trailing-whitespace`, `no-commit-to-branch`) en plus de clang-format.
   - Le compromis : des hooks trop lents ne seront pas adoptés ; `pre-commit install` reste nécessaire dans chaque clone.
3. **Configurer son dépôt GitHub** (15 min, avec la démo GitHub) - cours : `docs/overview/depot.md`
   - Protéger la branche principale : tout passe par une pull request.
   - Garder un historique propre : comparer rapidement merge commit et squash merge ; retenir le squash pour la formation, avec le titre et la description de la pull request comme message, et la suppression automatique de la branche fusionnée.
   - Les commits conventionnels : montrer la structure `type(étendue): description`, quelques types (`feat`, `fix`, `docs`, `ci`) et le lien avec SemVer, le changelog et release-please.
   - Démo (5 min) : la règle de protection de branche, les réglages des pull requests et l'onglet Actions.
   - **Si le temps le permet** : montrer le retrait du wiki et l'activation des Discussions dans les fonctionnalités du dépôt.
4. **GitHub Actions** (15 min) - cours : `docs/overview/intro-github-actions.md`
   - À partir de l'exemple `Print hello` du cours : fichier dans `.github/workflows/`, `name`, `on`, `jobs`, `runs-on`, `steps` et `run`. Nommer les trois niveaux workflow, travail, étape.
   - Les événements déclencheurs, les runners Linux, macOS et Windows, et `needs` pour enchaîner les travaux.
   - Le Marketplace : ne pas réécrire ce qui existe, comme `actions/checkout` ; savoir lire la documentation d'une action. Montrer qu'on peut aussi créer un workflow depuis l'interface GitHub, sans faire cette démo pendant le tour d'horizon.
   - Présenter `act` avec sa limite du cours : des workflows Linux dans une image Docker. **Si le temps le permet**, situer GitHub Actions parmi les autres services et GitLab CI/CD.
5. **La communication** (10 min) - cours : `docs/overview/communication.md`
   - Les questions qu'un utilisateur se pose : qui a le droit de l'utiliser (licence), que fait-il (readme), comment l'installer, comment s'en servir (documentation). Le readme donne une première vue, il ne remplace pas la documentation.
   - Les questions d'un contributeur : où poser une question, comment signaler un problème (templates d'issues), comment contribuer (`CONTRIBUTING.md`), quelles règles de conduite (`CODE_OF_CONDUCT.md`).
   - **Si le temps le permet** : détailler les types de documentation (démarrage, concepts, tutoriels et how-to, référence d'API, contribution) à réunir dans un espace unique.
   - Ce n'est pas entièrement automatisable, mais c'est ce qui fait venir et rester les autres. Pour toucher un public large, le cours recommande d'écrire code, documentation et messages de commit en anglais.

### Initialisation (1h20)

**Cours : `docs/practical_session/initialisation.md`.**

- **Figure** : étapes 1 et 4.
- **Le support** : présenter `splinart-cpp`, un code de generative art déjà écrit, sa licence BSD et ses répertoires `include`, `src`, `examples` et `tests`. Les dépendances à retrouver dans pixi sont `xtensor`, OpenCV et CLI11, auxquelles s'ajoutent le compilateur, CMake, Ninja et googletest. On ne demande pas de comprendre ou de modifier le C++ à cette étape.
- **Pourquoi** : partir d'un code qui compile chez son auteur et le rendre reproductible chez tout le monde, sur trois OS, avant même d'écrire la CI.
- **Ce qu'on met en place** : un dépôt local initialisé avec git puis un dépôt `splinart-cpp` sur GitHub, avec la branche `main` protégée et le squash merge configuré ; un `pixi.toml` avec les dépendances et les tâches `configure`, `build`, `start`, `configure_test`, `build_test`, `test` ; `pixi run test` qui passe.
- **Pièges**
  - Copier `material/0.initialization/required_files` **en dehors** du dépôt du cours, sinon on crée un dépôt git dans un dépôt git.
  - Ajouter les plateformes (`pixi workspace platform add linux-64 osx-arm64 win-64`) avant d'aller plus loin : la CI tournera sur les trois OS et le `pixi.lock` doit les couvrir.
  - Le premier `pixi install` est long (OpenCV, compilateur) : le lancer tôt.
  - Les tâches s'enchaînent avec `depends-on` ; tout construit dans `.build`.
  - Sans écran (machine distante, WSL sans affichage), `pixi run start` ne peut pas ouvrir de fenêtre : utiliser `.build/splinart-cpp --seed 42 --output cercle.png`.
  - Le test `image.same_as_reference` compare une image pixel par pixel : il est là pour attraper toute modification du dessin.
  - Protéger `main` dès maintenant : toutes les étapes suivantes passent par une pull request.
  - Commiter `pixi.toml` **et** `pixi.lock`.
- **Au-delà du C++** : la démarche est la même partout (décrire les dépendances, verrouiller les versions, nommer les commandes). En Python, les tâches seraient `pytest` ou `python -m build` ; en Rust, cargo fait une partie du travail, pixi apporte les dépendances système.

### Première action (1h)

**Cours : `docs/practical_session/first-action.md`.**

- **Figure** : étape 5.
- **Pourquoi** : « ça passe chez moi » ne suffit pas ; on veut la preuve, à chaque pull request et sur chaque OS, que le projet compile et que les tests passent.
- **Ce qu'on met en place** : `.github/workflows/ci.yml`, déclenché sur `pull_request`, qui installe pixi et lance `pixi run test` sur Linux, macOS et Windows avec une matrice.
- **Pièges**
  - Le workflow ne se déclenche que sur une pull request : pousser la branche ne suffit pas, il faut ouvrir la pull request.
  - Le premier échec (`pixi: command not found`) est voulu : il faut chercher une action d'installation de pixi dans le Marketplace.
  - L'action choisie installe l'environnement depuis le `pixi.lock` : un `pixi.toml` modifié sans `pixi lock` fait échouer la CI.
  - macOS et Windows sont plus lents à démarrer et à installer : activer le cache de l'action d'installation.
  - Fusionner avec `Squash and merge`, avec un titre de pull request conventionnel.
- **Pour aller plus loin** : un travail de plus sous Linux avec Clang, via un environnement pixi `test-clang` et un `include` dans la matrice. Les trois OS testent déjà GCC, Clang et Visual Studio, mais chacun sur un seul système. La solution est dans le cours, pas dans `material`.
- **Au-delà du C++** : le workflow ne contient que `pixi run test`. Pour un projet Python ou Rust, seule la tâche change ; la matrice, les déclencheurs et l'installation de pixi restent identiques.
- **Notes formateur, ne pas projeter avant la recherche** : la correction utilise `actions/checkout`, `prefix-dev/setup-pixi` avec `cache: true`, puis `pixi run test`. Donner le nom de l'action uniquement pour débloquer.

### pre-commit et cppcheck (1h15 le jour 1, 30 min le jour 2)

**Cours : `docs/practical_session/pre-commit.md`.**

- **Figure** : étapes 2, 3 et 5.
- **Pourquoi** : le code de `splinart-cpp` est mal formaté et ne suit aucune convention. Si on ne fixe pas de règles, chaque contributeur ajoute les siennes. On veut des règles vérifiées par une machine, en local avant le commit et en CI pour ceux qui n'ont pas installé les hooks.
- **Ce qu'on met en place** : un environnement pixi `lint` (pre-commit, cppcheck) ; `.pre-commit-config.yaml` et `.clang-format` ; dans `ci.yml`, un travail `pre-commit` et un travail `cppcheck` dont dépendent les tests (`needs`).
- **Pièges**
  - Les outils d'analyse sont regroupés dans une feature `lint`. L'environnement `default` reste inchangé ; l'environnement `lint` ajoute pre-commit et cppcheck aux dépendances du projet, avec le même `solve-group` pour conserver des versions communes.
  - En CI, les deux travaux n'utilisent pas la même installation : pour `pre-commit`, chercher une action dédiée dans le Marketplace et rester sur un seul OS ; pour `cppcheck`, installer l'environnement `lint` avec `setup-pixi` et utiliser le shell `pixi run -e lint bash {0}`.
  - `pre-commit install` est à faire dans chaque clone : sans lui, les hooks ne tournent pas en local.
  - Le premier `pre-commit run --all-files` reformate les fichiers et « échoue » : c'est normal, il faut ajouter les fichiers modifiés et commiter.
  - Le hook `no-commit-to-branch` interdit de commiter sur `main` : toujours travailler sur une branche.
  - cppcheck a besoin de `.build/compile_commands.json` : il faut configurer CMake avec `CMAKE_EXPORT_COMPILE_COMMANDS=ON` avant. Copier aussi le fichier de suppressions `.cppcheck` depuis `material/3.pre-commit/required_files`.
  - La commande cppcheck écrit ses diagnostics dans `cppcheck_err.txt` : l'étape suivante doit afficher ce fichier et échouer s'il n'est pas vide.
  - Le premier passage de cppcheck échoue (une variable `unused` dans `spline.hpp`) : c'est voulu.
  - `needs` prend l'identifiant du travail, pas son titre. À la fin, `tests` dépend de `pre-commit` **et** de `cppcheck`.
- **Au-delà du C++** : pre-commit est le même outil pour tous les langages, seuls les hooks changent (ruff pour Python, rustfmt et clippy pour Rust). Le schéma « vérifications rapides, puis tests » vaut pour tout projet.
- **Notes formateur, ne pas projeter avant la recherche** : le travail `pre-commit` de la correction utilise `actions/setup-python` et `pre-commit/action`. Donner ces noms uniquement pour débloquer.

### Bilan du jour 1

Pas de créneau dédié : 5 min en fin de pre-commit, à 17h25, pour dire où reprendre le lendemain.

## Jour 2

### Retour sur le jour 1 (10 min)

- La figure jusqu'à l'étape 5 : ce qui est en place.
- Où en est chacun ; ceux qui n'ont pas fini pre-commit le finissent jusqu'à 10h10, les autres peuvent commencer à lire le chapitre documentation.
- Décider si les travaux longs restent au programme (plus de 45 min de retard : facultatifs).

### Fin de pre-commit (30 min)

Deux slides de reprise dans `jour-2/01-fin-pre-commit`, sans refaire toute l'introduction du jour 1 : le schéma final `pre-commit` et `cppcheck` vers `tests`, puis le point de reprise dans `docs/practical_session/pre-commit.md` avec la correction et la commande locale `pixi run -e lint pre-commit install`. Les participants qui ont terminé commencent `docs/practical_session/documentation.md`.

### Documentation (1h30)

**Cours : `docs/practical_session/documentation.md`.**

- **Figure** : étape 6.
- **Pourquoi** : une documentation qui n'est pas construite automatiquement finit par ne plus correspondre au code. On veut qu'elle soit reconstruite à chaque changement et publiée à une adresse unique, celle du dépôt de référence.
- **Ce qu'on met en place** : le dossier fourni `doc/`, un environnement pixi `doc` (Sphinx, MyST, Doxygen, Breathe et le thème pydata) et la tâche `pixi run -e doc doc` ; `doc.yml` qui construit la documentation, dépose `doc/build/html` comme artifact et la publie sur GitHub Pages depuis `main` uniquement.
- **Workflow final à faire dessiner** : déclenché sur les pull requests vers `main`, les push sur `main` et manuellement ; le travail `build` ne tourne que dans le dépôt de référence ; le travail `deploy` ajoute la condition sur `main`. `ci.yml` ignore les changements limités à `doc/**`.
- **Pièges**
  - L'environnement `doc` n'a pas besoin du compilateur : `no-default-feature = true`.
  - Régler `Settings > Pages > Source` sur `GitHub Actions` avant le premier déploiement.
  - Le déploiement a besoin de permissions (`contents: read`, `pages: write`, `id-token: write`) et de l'environnement `github-pages`.
  - Sur un dépôt neuf, la première version du cours lance `deploy` depuis la référence de la pull request. Or l'environnement `github-pages` n'autorise par défaut que la branche principale : l'échec de la règle de protection est attendu. Le faire constater, puis le résoudre plus loin avec la condition sur le dépôt et `github.ref == 'refs/heads/main'`, sans relâcher les règles de protection.
  - Ajouter le bloc `concurrency` du cours : un nouveau push annule l'ancienne exécution de la même référence, sans annuler celle d'une autre pull request ou de `main`.
  - `needs: build` doit reprendre le nom de votre travail de construction.
  - Les quatre questions du cours (déclenchement, forks, branche, `ci.yml` relancé pour rien) sont le cœur de l'étape : `on` (`branches`, `paths-ignore`, `workflow_dispatch`) et `if` (`github.repository`, `github.ref`). L'exemple `paths` sert à expliquer le filtrage, mais le `doc.yml` final de la correction ne filtre pas les chemins.
  - Dans `if: github.repository == '...'`, mettre son propre login.
- **Au-delà du C++** : la chaîne Sphinx + Doxygen + Breathe est propre au C++. En Python, Sphinx ou MkDocs ; en Rust, rustdoc. Le workflow (construire, déposer l'artifact, publier depuis `main`, ignorer les forks) reste le même.
- **Pour aller plus loin, sans le faire pendant l'atelier** : la fin du chapitre explique `sphinx-quickstart`, la génération du `doxyfile` et la configuration de Sphinx. Une courte slide peut en donner le repère, sans reprendre toute la configuration.

### Travaux longs (1h15, facultatifs en cas de retard)

**Cours : `docs/practical_session/long-work.md`.**

- **Figure** : étape 5, côté vérifications de nuit.
- **Pourquoi** : certaines vérifications sont trop longues pour qu'un contributeur les attende à chaque pull request (ici clang-tidy). On les lance la nuit, et seulement si la branche principale a changé.
- **Ce qu'on met en place** : `long_run.yml`, déclenché par `schedule` (cron `0 0 * * *`) et, dans la correction, par `pull_request` pour le tester ; un travail `check_new_commit` qui compte les commits des dernières 24 h et expose `nb_commits` ; un travail `clang-tidy-check` qui ne tourne que si ce nombre est positif.
- **Pièges**
  - `schedule` ne tourne que sur la branche par défaut, en heure UTC, et souvent avec du retard : pour tester, déclencher aussi sur `pull_request` (c'est ce que fait la correction).
  - Après 60 jours sans activité sur un dépôt public, GitHub désactive le workflow tout entier, y compris son déclenchement sur pull request. Le réactiver dans l'onglet Actions ou avec `gh workflow enable`.
  - La sortie d'un travail se déclare à deux endroits : `>> "$GITHUB_OUTPUT"` dans l'étape (avec un `id`) et `outputs` au niveau du travail.
  - Ajouter trois outils à la feature `lint` : `clang-tools` fournit `clang-tidy` et `run-clang-tidy`, `clang` fournit les en-têtes internes du compilateur, et `compdb`, pris sur PyPI, ajoute les fichiers d'en-tête à la base de compilation. CMake et compdb produisent ici le `compile_commands.json` attendu à la racine.
  - `-extra-arg=-isystem$CONDA_PREFIX/include` permet à clang-tidy de retrouver les en-têtes des dépendances conda que CMake n'écrit pas dans la base de compilation.
  - Le fichier `.clang-tidy` est dans `material/5.long-run/required_files`.
  - Le premier passage échoue (par exemple `drawPiXel`) : corriger jusqu'à ce qu'il passe.
- **Au-delà du C++** : le cron, les sorties de travaux et les conditions sont les mêmes pour tout langage ; les tests longs peuvent être des tests de performance, des cas de validation numériques, une analyse de type complète (mypy strict).

### Versions et release-please (1h05, dont 15 min d'introduction)

**Cours : `docs/practical_session/packaging.md`, de « Première version » à « Création automatique d'une nouvelle version ».**

- **Figure** : étape 7, côté version.
- **Pourquoi** : publier une version à la main est long et source d'erreurs (oublier le changelog, le tag, le numéro). On veut qu'une version se décide en un clic.
- **Ordre du cours** : initialiser `version.txt` et la release `v0.0.1` ; vérifier les titres de pull requests ; automatiser les versions avec release-please. La construction du paquet commence à 16h00.
- **Ce qu'on met en place** : `check-pr-title.yml`, puis release-please pour calculer la version et le changelog à partir des commits conventionnels.
- **SemVer** : reprendre le schéma du cours et relier `fix` à la version corrective, `feat` à la version mineure. Le projet reste en majeure `0` ; annoncer ce choix au lieu de laisser croire que toute montée mineure garantit l'absence de rupture.
- **Pièges**
  - Créer le compte anaconda.org dès 14h40 pour laisser passer la validation par e-mail pendant cette première partie ; il ne sera utilisé qu'à 16h00.
  - Le changelog est construit à partir des messages des commits de `main` : avec le squash merge, c'est le titre de la pull request qui compte, d'où sa vérification.
  - Vérifier le titre avec `pull_request` sur `opened`, `edited` et `synchronize`, pas `pull_request_target` (droits d'écriture et secrets exposés aux forks). La permission `pull-requests: read` suffit.
  - Il faut amorcer : `version.txt` à `0.0.1` et une release `v0.0.1` créée à la main.
  - Les deux fichiers `release-please-config.json` et `.release-please-manifest.json` sont fournis. La clé `packages` de `release-please-config.json` est indispensable : sans elle, release-please ne fait rien et ne signale rien.
  - Des commits uniquement de type `chore`, `ci` ou `docs` ne suffisent pas à ouvrir une pull request de version avec cette configuration. Avant le test, fusionner au moins une pull request dont le titre de squash est `fix:` ou `feat:`, par exemple une petite correction du readme. Le nombre de commits depuis `v0.0.1` ne suffit donc pas comme critère.
  - release-please se lance deux fois : la première ouvre la pull request de version, qu'il faut fusionner ; la seconde crée alors la release.
  - Les événements créés avec `GITHUB_TOKEN` ne déclenchent pas d'autres workflows : il faut un jeton personnel *fine-grained* (`Contents` et `Pull requests` en lecture-écriture), dans le secret `RELEASE_PLEASE`, sinon `conda.yml` ne se déclenche jamais.
  - Autoriser GitHub Actions à créer des pull requests (`Settings > Actions > General`).
- **Avant la pause** : vérifier que chacun sait où reprendre dans le cours et que le compte anaconda.org est validé. La slide « au-delà du C++ et rattrapage » est commune à toute la séquence et arrive à la fin de la deuxième introduction.

### Construction et publication du paquet conda (1h05, dont 15 min d'introduction)

**Cours : `docs/practical_session/packaging.md`, section « Packaging conda ».**

- **Figure** : étape 7, côté paquet.
- **Pourquoi** : vérifier d'abord chaque étape en local permet de comprendre la chaîne avant de l'automatiser. À la fin, une release publiée doit suffire à construire et déposer le paquet.
- **Ce qu'on met en place** : une recette rattler-build testée localement, un premier dépôt manuel sur anaconda.org, puis `conda.yml` pour construire et publier à chaque release.
- **Pièges**
  - La recette comprend `recipe.yaml`, `build.sh` et `build.bat`. La version vient de la variable `VERSION`, les sources du dépôt parent et le test vérifie que `splinart-cpp --help` répond.
  - Utiliser `pixi exec rattler-build` en local, comme dans le cours : l'outil reste dans un environnement temporaire et ne perturbe pas les dépendances du projet. La version vient de `VERSION=$(cat version.txt)`, ou de son équivalent PowerShell.
  - Vérifier le paquet dans un projet `test-splinart` séparé : d'abord avec le channel local `output`, puis avec son channel anaconda.org. Garder `conda-forge` en premier dans les channels et ajouter le sien après. Ajouter `output/` à `.gitignore`.
  - Reconstruire la même version : supprimer le répertoire `output` d'abord.
  - `conda.yml` construit sur chaque pull request et sur demande (`workflow_dispatch`), ainsi que sur `release: published`. Il ne dépose sur anaconda.org que si `github.event_name == 'release'`.
  - Pour tester ce dernier déclencheur, il faut une nouvelle release après la fusion de `conda.yml`. Si les commits depuis la dernière release sont seulement de type `ci`, `docs` ou `chore`, release-please n'en créera pas : utiliser un titre `feat:` ou `fix:` pour la pull request de packaging, ou fusionner ensuite une petite correction `fix:` du readme.
  - La matrice contient quatre runners : Linux, macOS Intel (`macos-15-intel`), macOS Apple Silicon (`macos-latest`) et Windows.
  - La construction n'a pas besoin d'installer l'environnement du projet (`run-install: false`). L'étape `Read the version` exporte `VERSION` via `$GITHUB_ENV` avec `shell: bash`, y compris sous Windows.
  - Ne jamais commiter le token anaconda.org. Remplacer `votre_compte` et le nom du secret `ANACONDA_TOKEN` par les siens ; le workflow transmet le secret à rattler-build via `ANACONDA_API_KEY`.
- **Au-delà du C++** : release-please et les commits conventionnels ne dépendent pas du langage. Le paquet, si : la même recette conda sert pour tout langage, PyPI pour Python, crates.io pour Rust, et pour la diffusion réelle on vise conda-forge plutôt qu'un channel personnel.
- **Rattrapage** : reprendre le tableau commun avec `material/6.packaging/solution`, la release `v0.0.1`, les deux jetons et le droit de GitHub Actions à créer des pull requests.

### Conclusion (25 min)

**Cours : `docs/conclusion.md`.**

- La figure complète : ce que chacun a mis en place.
- Montrer le rendu final sur [gouarin/splinart-cpp](https://github.com/gouarin/splinart-cpp), qui contient aussi les fichiers de communication non écrits pendant l'atelier.
- **Pour votre projet** : la checklist dans l'ordre de la figure, avec pour chaque point le rôle et des outils dans plusieurs langages.
  1. Décrire l'environnement (pixi) et nommer les commandes.
  2. Protéger la branche principale, squash merge, commits conventionnels.
  3. pre-commit avec un formateur et une analyse statique rapide.
  4. Une CI qui relance pre-commit et les tests sur les OS visés.
  5. La documentation construite et publiée par la CI.
  6. Les vérifications longues la nuit.
  7. release-please, puis un paquet.
  8. Licence, readme, `CONTRIBUTING.md`, templates d'issues, code de conduite.
- Ce qui a été évoqué mais pas pratiqué ou approfondi : GitLab CI/CD, PyPI, la publication sur conda-forge, la couverture de code, ainsi que la rédaction de `CONTRIBUTING.md` et du code de conduite. Le readme et les templates d'issues et de pull requests ont leur chapitre bonus, de même que le cadre face aux agents de code.
- Tour de table et retours sur cette première édition.
- Le lien vers le site et vers les issues du cours.

## Organisation des slides

- `slides/jour-1/slides.md` et `slides/jour-2/slides.md` importent un fichier par section (`src: ./pages/10-initialisation.md`).
- `routerMode: hash` dans les deux decks (voir `test_slides_router_mode_hash`).
- `ProcessFigure` est partagé par les deux decks : il fait partie du thème local `slides/theme`.
- Le deck `slides/overview` est remplacé, et le menu « Slides » du site pointe vers les deux jours.
- La sidebar du site suit l'ordre de la figure pour le tour d'horizon : environnement, faciliter l'ajout de code, configurer son dépôt, GitHub Actions, communication.
- Les références `docs/...` de ce plan deviennent des liens vers les pages publiées du cours dans les slides, pas des liens vers les sources Markdown.

### Fichiers et séquences à écrire

Les titres ci-dessous donnent la séquence des slides de chaque fichier. Les introductions pratiques suivent le gabarit de 15 min et restent limitées à 7 slides : si un point est trop dense, le détailler dans les notes ou le cours plutôt que d'ajouter une slide.

| Fichier | Séquence des slides |
|---|---|
| `slides/jour-1/pages/00-accueil.md` | Titre ; objectifs ; public et prérequis ; fonctionnement en autonomie ; emploi du temps des deux jours ; liens du cours et des decks |
| `slides/jour-1/pages/01-installation.md` | Checklist des comptes et outils ; configuration de git et accès à GitHub ; installation de pixi ; attention Windows ; vérification avec `pixi run test` ; pendant le téléchargement, annonce de la suite |
| `slides/jour-1/pages/02-processus.md` | Figure construite de l'idée aux contributeurs ; rôle d'un cadre de développement ; tableau « un rôle, plusieurs outils » ; correspondance entre la figure et les étapes de la formation |
| `slides/jour-1/pages/03-tour-d-horizon.md` | Cinq groupes dans l'ordre de la figure : environnement et démo pixi ; formatage, analyse statique et pre-commit ; configuration du dépôt et démo GitHub ; vocabulaire GitHub Actions et Marketplace ; communication avec utilisateurs et contributeurs |
| `slides/jour-1/pages/10-initialisation.md` | Figure étapes 1 et 4 ; présentation de `splinart-cpp` ; pourquoi un environnement reproductible ; résultat attendu ; pièges locaux et pixi ; réglages GitHub ; au-delà du C++ et rattrapage |
| `slides/jour-1/pages/11-premiere-action.md` | Figure étape 5 ; pourquoi tester ailleurs que sur sa machine ; du premier workflow à la matrice trois OS ; échec volontaire sans pixi ; pièges de déclenchement et de matrice ; au-delà du C++ et rattrapage |
| `slides/jour-1/pages/12-pre-commit.md` | Figure étapes 2, 3 et 5 ; pourquoi automatiser les règles ; feature et environnement `lint` ; hooks locaux ; schéma `pre-commit` + `cppcheck` puis `tests` ; principaux pièges locaux et CI ; au-delà du C++, rattrapage et point de reprise pour le jour 2 |
| `slides/jour-2/pages/00-retour.md` | Figure jusqu'à l'étape 5 ; état attendu du dépôt ; point sur l'avancement ; décision sur l'étape facultative |
| `slides/jour-2/pages/01-fin-pre-commit.md` | Rappel du schéma final de `ci.yml` ; reprise du chapitre, correction et installation locale des hooks ; les participants à jour commencent la documentation |
| `slides/jour-2/pages/10-documentation.md` | Figure étape 6 ; pourquoi publier une documentation à jour ; construction locale avec l'environnement `doc` ; schéma build/artifact/deploy ; quatre questions sur les déclencheurs et conditions ; permissions et pièges GitHub Pages, dont l'échec attendu de la première version ; au-delà du C++, rattrapage et repère vers la configuration Sphinx/Doxygen |
| `slides/jour-2/pages/11-travaux-longs.md` | Figure étape 5 ; tests rapides contre travaux de nuit ; cron, nombre de commits et sorties entre travaux ; outils clang-tidy et base de compilation ; principaux pièges ; au-delà du C++ et rattrapage |
| `slides/jour-2/pages/12-versions.md` | Figure étape 7 côté version ; pourquoi automatiser et ordre de la séquence ; première version et vérification du titre ; SemVer ; commit `feat` ou `fix` indispensable, ouverture puis fusion de la pull request de version, second passage de release-please ; jetons et permissions ; état attendu avant la pause et création du compte anaconda.org |
| `slides/jour-2/pages/13-packaging.md` | Figure étape 7 côté paquet ; pourquoi valider en local avant d'automatiser ; recette rattler-build ; construction et test dans un projet séparé ; dépôt manuel sur anaconda.org ; schéma final de `conda.yml`, quatre runners, export de `VERSION` et nouveau commit `feat` ou `fix` pour la release de test ; principaux pièges, au-delà du C++ et rattrapage |
| `slides/jour-2/pages/14-readme-templates.md` | Figure étapes 8 et 9 ; pourquoi la page d'accueil et les templates ; templates d'abord, readme ensuite ; pièges des formulaires ; badges et pièges du readme ; au-delà du C++ et correction |
| `slides/jour-2/pages/15-agents.md` | Fonctionnement d'un agent et contexte ; exemple de demande ; consigne, retour local, garanti ; contenu du modèle copier ; permissions, secrets et données externes ; vidéo de démonstration ; exercice sur `splinart-cpp` |
| `slides/jour-2/pages/90-conclusion.md` | Figure complète ; ce qui est maintenant automatisé ; checklist « Pour votre projet » ; sujets non pratiqués ; liens vers le projet final et les issues ; tour de table |
