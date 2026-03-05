# Test Plan

## Unit tests
- Schema validation for project/source/deck payloads.
- Synthesis output contract checks:
  - themes non-empty
  - contradictions list returned
  - every claim has citation list in strict mode.
- PPT generator tests:
  - output file created
  - slide count equals expected outline length + title slide.

## Integration tests
- API flow: create project -> add source -> synthesize -> generate deck.
- Artifact persistence: generated pptx path is returned and file exists.
- Worker contract stubs produce expected status payloads.

## Evaluation sets (summarization quality)
- Gold dataset of 25 multi-source projects with human-tagged themes.
- Metrics:
  - citation coverage (% claims with evidence)
  - contradiction recall
  - theme precision/recall against gold labels
  - executive readability score (human rubric)

## Regression gates
- Block release if citation coverage < 95% in strict mode.
- Block release if uncited claims appear in final deck JSON.
- Alert if TTFS p95 regresses > 20% week-over-week.
