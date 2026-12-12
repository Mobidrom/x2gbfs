# Helm charts (MOBIDROM deployment)

Charts for running x2gbfs as MobiDP importer workflows (Argo WorkflowTemplates / CronWorkflows, based on
`mobidp-base-importer-chart`). This folder is the source of truth; `mobidp-configuration` holds only the
environment values (`env-values.yaml`) and a pulled copy of the published chart.

| Chart                    | Deployed to (mobidp-configuration)                             |
|--------------------------|----------------------------------------------------------------|
| `x2gbfs-extractor`       | `workflows-helm/mobidp-extractor/x2gbfs-extractor/<env>`       |
| `x2gbfs-cambio-importer` | `workflows-helm/mobidp-importer/x2gbfs-cambio-importer/<env>`  |
| `x2gbfs-mikar-importer`  | `workflows-helm/mobidp-importer/x2gbfs-mikar-importer/<env>`   |

Environment-specific values (S3 bucket in `SERVER_URL`/`TARGET_PATH`, namespace, credentials that exist only in one
environment) belong in `env-values.yaml` in mobidp-configuration, not here. Chart defaults match prod.

## Publishing (manual)

This repository is a fork and does not use the shared MOBIDROM CI, so charts are published by hand:

1. Bump `version` in the chart's `Chart.yaml` (SemVer).
2. Package and push (needs `helm registry login ghcr.io` with a token that has `write:packages`):

   ```bash
   CHART=x2gbfs-mikar-importer
   helm dependency update charts/${CHART}
   helm lint charts/${CHART}
   helm package charts/${CHART} -d /tmp/charts
   helm push /tmp/charts/${CHART}-<version>.tgz oci://ghcr.io/mobidrom/x2gbfs/charts
   ```

3. Roll out: in mobidp-configuration run the workflow **Update Application Matrix** with
   `artifact_type: chart`, `config_type: workflows-helm`, `helm_repo: x2gbfs/charts`,
   `artifact_matrix: [{"name":"<chart>","version":"<version>"}]`, first for `release`, then for `prod`:

   ```bash
   gh workflow run update-application-matrix.yaml -R Mobidrom/mobidp-configuration \
     -f artifact_type=chart -f config_type=workflows-helm -f environment=release \
     -f helm_repo=x2gbfs/charts -f 'artifact_matrix=[{"name":"x2gbfs-mikar-importer","version":"<version>"}]'
   ```

The image `ghcr.io/mobidrom/x2gbfs/x2gbfs-extractor` is referenced in `charts/x2gbfs-extractor/values.yaml`
(`importerStep.image.tag`); bump it there when a new image is released.
