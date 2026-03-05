# System Architecture

```mermaid
flowchart LR
  FE[React Frontend\nDashboard + Ingest + Synthesis + Deck Builder] --> API[FastAPI Backend]
  API --> Q[Job Queue]
  API --> DB[(Postgres Metadata DB)]
  API --> OBJ[(S3/Object Store)]
  API --> IDX[(Hybrid Index\nVector + BM25)]

  Q --> ING[Ingestion Agent Worker]
  Q --> TRN[Transcription Agent Worker]
  Q --> PAR[Parsing Agent Worker]
  Q --> CHK[Chunk/Index Agent Worker]
  Q --> SYN[Synthesis Agent Worker]
  Q --> ARC[Deck Architect Worker]
  Q --> SLD[Slide Writer Worker]
  Q --> AUD[QA Evidence Auditor Worker]

  ING --> OBJ
  TRN --> OBJ
  PAR --> OBJ
  CHK --> IDX
  SYN --> DB
  ARC --> DB
  SLD --> DB
  AUD --> DB

  SLD --> PPT[PPT Generator Module\npython-pptx]
  PPT --> OBJ
  API --> FE
```

## Execution pattern
1. Client uploads sources and creates project.
2. Backend registers `Source` records and enqueues parse/transcribe jobs.
3. Workers emit `Artifact` and `Chunk` outputs with citation span maps.
4. Synthesis + deck pipeline produces structured JSON outline.
5. Evidence auditor blocks/corrects uncited claims.
6. PPT generator renders deck and stores URI.
7. Frontend shows progress stream and review surfaces.
