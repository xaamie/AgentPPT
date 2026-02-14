# Agent Tool Contracts

## Common contract fields
- `project_id: string`
- `run_id: string`
- `inputs: object`
- `strict_mode: boolean`
- `output_version: string`

## Ingestion Agent
**Input**
```json
{"sources": [{"type": "file|youtube|web|audio|video", "uri": "...", "metadata": {}}]}
```
**Output**
```json
{"accepted_sources": [{"source_id": "uuid", "hash": "sha256", "status": "processing"}], "rejected": []}
```

## Transcription Agent
**Input**
```json
{"source_id": "uuid", "language_hint": "en", "diarization": false}
```
**Output**
```json
{"artifact_id": "uuid", "transcript_uri": "s3://...", "spans_map_uri": "s3://...", "confidence": 0.92}
```

## Parsing Agent
**Input**
```json
{"source_id": "uuid", "ocr_fallback": true}
```
**Output**
```json
{"artifact_id": "uuid", "text_uri": "s3://...", "tables_uri": "s3://...", "spans_map_uri": "s3://..."}
```

## Chunking + Indexing Agent
**Input**
```json
{"artifact_ids": ["uuid"], "chunk_size": 900, "overlap": 120}
```
**Output**
```json
{"chunk_ids": ["uuid"], "index_stats": {"vector_count": 1200, "bm25_docs": 1200}}
```

## Synthesis Agent
**Input**
```json
{"project_id": "uuid", "query": "default executive synthesis", "max_themes": 8}
```
**Output**
```json
{"themes": [{"name": "...", "summary": "...", "claims": [{"text": "...", "citations": [{"source_id": "uuid", "locator": {"page_range": "3-4"}}]}]}], "contradictions": [], "open_questions": []}
```

## Deck Architect Agent
**Input**
```json
{"synthesis_id": "uuid", "audience": "Exec", "slide_count": 10, "tone": "analytical"}
```
**Output**
```json
{"storyline": ["..."], "slides": [{"title": "...", "purpose": "decision", "chart_hint": "bar"}]}
```

## Slide Writer Agent
**Input**
```json
{"deck_outline": {}, "citation_style": "footnotes"}
```
**Output**
```json
{"slides": [{"title": "...", "bullets": ["..."], "notes": "...", "citations": []}]}
```

## QA & Evidence Auditor Agent
**Input**
```json
{"slides": [], "strict_mode": true}
```
**Output**
```json
{"pass": true, "coverage": 0.97, "flags": [{"slide": 3, "issue": "weak evidence"}]}
```

## UX Copilot Agent
**Input**
```json
{"project_state": {}, "user_intent": "refine slide 5"}
```
**Output**
```json
{"next_best_actions": ["Narrow to APAC sources", "Increase confidence threshold to 0.8"]}
```
