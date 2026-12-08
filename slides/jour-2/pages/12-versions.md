---
layout: section
---

# Versions et release-please

1h05 · cours : <a href="https://gouarin.github.io/dev_env_and_automatisation/practical_session/packaging">version et packaging</a>

<!--
14h40. Commencer par faire créer le compte anaconda.org : la validation par e-mail prend du temps.
-->

---
layout: figure
---

<ProcessFigure :step="7" :focus="7" />

<!--
Étape 7, côté version. Le paquet vient à 16h00.
-->

---

## Une version en un clic

- Publier à la main, c'est oublier le changelog, le tag ou le numéro.
- On veut que la version et le changelog se calculent à partir des commits.
- Il ne reste qu'à fusionner une pull request.

<p class="dv-ref">Dans l'ordre : <code>version.txt</code> et la release <code>v0.0.1</code>, la vérification des titres de pull requests, puis release-please.</p>

---

## SemVer

```text
MAJEURE . MINEURE . CORRECTIVE
   0    .    3    .     1
```

- `fix` augmente la version corrective, `feat` la version mineure.
- Tant que la majeure vaut `0`, une version mineure peut tout casser.
- Le projet reste en `0.x` pendant la formation.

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

1. Fusionnez une pull request `feat:` ou `fix:` : les commits `ci`, `docs` ou `chore` ne déclenchent rien.
2. Le premier passage ouvre la pull request de version. Fusionnez-la.
3. Le second passage crée la release et le tag.

<!--
Amorcer : version.txt à 0.0.1 et une release v0.0.1 créée à la main.
release-please-config.json et .release-please-manifest.json sont fournis. Sans la clé packages, release-please ne fait rien et ne le signale pas.
-->

---

## Jetons et permissions

- Les événements créés avec `GITHUB_TOKEN` ne déclenchent pas d'autres workflows.
- Créez un jeton personnel *fine-grained* : `Contents` et `Pull requests` en lecture-écriture.
- Rangez-le dans le secret `RELEASE_PLEASE`.
- Autorisez GitHub Actions à créer des pull requests : `Settings > Actions > General`.

<!--
Sans ce jeton, conda.yml ne se déclenchera jamais sur la release.
Avant la pause : chacun sait où reprendre, et le compte anaconda.org est validé.
-->
