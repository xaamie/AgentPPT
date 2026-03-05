# REST API Endpoints

## Projects
- `POST /api/v1/projects` create project
- `GET /api/v1/projects` list projects
- `GET /api/v1/projects/{project_id}` get project detail

## Sources & Ingestion
- `POST /api/v1/projects/{project_id}/sources` register source metadata
- `POST /api/v1/projects/{project_id}/uploads:sign` create signed upload URL
- `POST /api/v1/projects/{project_id}/ingest` enqueue ingestion workflow
- `GET /api/v1/projects/{project_id}/sources` list sources

## Pipeline Status
- `GET /api/v1/projects/{project_id}/jobs` list jobs and states
- `GET /api/v1/jobs/{job_id}` get job detail/log summary

## Synthesis
- `POST /api/v1/projects/{project_id}/synthesis` generate synthesis
- `GET /api/v1/projects/{project_id}/synthesis/{synthesis_id}` get synthesis
- `GET /api/v1/projects/{project_id}/themes` list themes

## Decks
- `POST /api/v1/projects/{project_id}/decks` generate deck from synthesis
- `GET /api/v1/projects/{project_id}/decks` list deck versions
- `GET /api/v1/decks/{deck_id}` get deck metadata and outline
- `POST /api/v1/decks/{deck_id}/audit` run QA evidence audit
- `POST /api/v1/decks/{deck_id}/regenerate-slide` scoped regeneration

## Export
- `GET /api/v1/decks/{deck_id}/download` signed PPTX URL
- `GET /api/v1/projects/{project_id}/exports/clusters.json`
- `GET /api/v1/projects/{project_id}/exports/summary.docx`
