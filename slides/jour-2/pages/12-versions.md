---
layout: section
---

# Versions et release-please

Cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/practical_session/packaging">version et packaging</a>

<!--
14h40–15h45, 1h05, dont 15 min d'introduction, puis pause jusqu'à 16h00.
Commencer par faire créer le compte anaconda.org : la validation par e-mail prend du temps.
-->

---
layout: figure
---

<ProcessFigure :step="7" :focus="7" />

<!--
Étape 7, côté version. Le paquet vient à 16h00.
-->

---

## Une release à partir de l'historique

- Numéro de version, changelog, tag et archive doivent rester cohérents.
- Avec le squash merge, les titres des pull requests fournissent les informations nécessaires.
- release-please prépare la release ; vous relisez et fusionnez sa pull request avant de lancer la publication.

<p class="dv-ref">Dans l'ordre : <code>version.txt</code> et la release <code>v0.0.1</code>, la vérification des titres de pull requests, puis release-please.</p>

---

## SemVer

```text
MAJEURE . MINEURE . CORRECTIVE
   0    .    3    .     1
```

- `fix` augmente la version corrective, `feat` la version mineure.
- En `0.x`, l'API n'est pas encore considérée comme stable.
- Le projet reste dans cette phase pendant la formation.

---

## Le titre de la pull request compte

- Avec le squash merge, le titre devient le message du commit sur `main`.
- release-please construit le changelog à partir de ces messages.
- `check-pr-title.yml` vérifie le titre sur `opened`, `edited` et `synchronize`.

<!--
Utiliser pull_request, pas pull_request_target : ce dernier donne les droits d'écriture et les secrets aux forks. La permission pull-requests: read suffit.
-->

---

## release-please en trois temps

1. Fusionnez une pull request `feat:` ou `fix:` : seuls, les commits `ci`, `docs` ou `chore` ne suffisent pas à créer une release.
2. Le premier passage ouvre la pull request de version. Fusionnez-la.
3. Le second passage crée la release et le tag.

<!--
Amorcer : version.txt à 0.0.1 et une release v0.0.1 créée à la main.
release-please-config.json et .release-please-manifest.json sont fournis. Sans la clé packages, release-please ne fait rien et ne le signale pas.
-->

---

## Jetons et permissions

- Les événements créés avec `GITHUB_TOKEN` ne déclenchent pas d'autres workflows.
- Créez un jeton personnel *fine-grained*, limité à votre dépôt : `Contents` et `Pull requests` en lecture-écriture.
- Rangez-le dans le secret `RELEASE_PLEASE`.
- Autorisez GitHub Actions à créer des pull requests : `Settings > Actions > General`.

<!--
Sans ce jeton, conda.yml ne se déclenchera jamais sur la release.
Avant la pause : chacun sait où reprendre, et le compte anaconda.org est validé.
-->
