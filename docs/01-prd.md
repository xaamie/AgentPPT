# AgentPPT PRD (Concise)

## One-line goal
Turn messy, multi-format inputs (docs, audio, YouTube) into a defensible synthesis and an executive presentation fast, traceable, and user-friendly.

## Target users
- Executives
- Program leaders
- Researchers
- Consultants
- Product managers

## Jobs-to-be-done
1. Upload/connect mixed sources (files, web URLs, YouTube, audio/video).
2. Extract text, structure, and metadata.
3. Synthesize themes, clusters, contradictions, and evidence-backed insights.
4. Generate executive-ready PowerPoint with citations and speaker notes.
5. Refine with scoped regeneration and version diffs.

## Inputs
- Documents: PDF, DOCX, PPTX, XLSX, CSV, TXT, HTML, MD
- Media: MP3, M4A, WAV, MP4
- Links: YouTube URL, web page URL
- Optional: folder/batch drag-and-drop

## Outputs
- Synthesis report: themes, clusters, evidence, contradictions, confidence
- PPTX deck: storyline, slides, visuals, appendix, per-claim citations
- Optional: DOCX summary, JSON clusters, transcripts

## Non-functional requirements
- **Traceability:** every insight links to source spans (page/time/url)
- **Quality:** retrieval + evidence gating to reduce hallucination
- **Speed:** progressive updates, streaming, async background processing
- **Privacy:** encryption at rest, signed URLs, least privilege, optional PII redaction
- **Scalability:** hundreds of sources and multi-hour media

## Success metrics
- Time-to-first-synthesis (TTFS)
- Time-to-deck (TTD)
- Deck acceptance/edit rate
- Evidence coverage (% claims cited)
- Retention/export rate

## MVP scope
- Multi-file upload and URL ingestion
- Parse/transcribe pipeline with citation spans
- Theme/cluster synthesis with confidence labels
- 10-slide default PPTX generation with speaker notes + citations
- QA pass for citation coverage and contradiction surfacing
