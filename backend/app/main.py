from fastapi import FastAPI, HTTPException

from app.schemas import DeckRequest, ProjectCreate, SourceCreate
from app.services.repository import PROJECTS, SOURCES, SYNTHESIS, DECKS, add_source, create_project
from app.services.synthesis import synthesize
from app.services.ppt_generator import generate_exec_deck

app = FastAPI(title="AgentPPT API", version="0.1.0")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/api/v1/projects")
def post_project(payload: ProjectCreate) -> dict:
    return create_project(payload.name, payload.owner)


@app.get("/api/v1/projects")
def list_projects() -> list[dict]:
    return list(PROJECTS.values())


@app.post("/api/v1/projects/{project_id}/sources")
def post_source(project_id: str, payload: SourceCreate) -> dict:
    if project_id not in PROJECTS:
        raise HTTPException(status_code=404, detail="project not found")
    return add_source(project_id, payload.type, payload.uri, payload.metadata)


@app.post("/api/v1/projects/{project_id}/synthesis")
def post_synthesis(project_id: str) -> dict:
    if project_id not in PROJECTS:
        raise HTTPException(status_code=404, detail="project not found")
    synthesis = synthesize(project_id, len(SOURCES.get(project_id, [])))
    SYNTHESIS[project_id] = synthesis.model_dump()
    return SYNTHESIS[project_id]


@app.post("/api/v1/projects/{project_id}/decks")
def post_deck(project_id: str, payload: DeckRequest) -> dict:
    if project_id not in PROJECTS:
        raise HTTPException(status_code=404, detail="project not found")
    synthesis = SYNTHESIS.get(project_id)
    if not synthesis:
        raise HTTPException(status_code=400, detail="run synthesis first")

    slides = []
    for theme in synthesis["themes"][: payload.slide_count - 2]:
        slides.append(
            {
                "title": theme["name"],
                "bullets": [theme["summary"], f"Confidence: {theme['confidence']:.2f}"],
            }
        )

    output = generate_exec_deck(
        output_path=f"artifacts/{project_id}/deck-v{len(DECKS[project_id]) + 1}.pptx",
        title=f"Executive Synthesis - {PROJECTS[project_id]['name']}",
        slides=slides,
    )
    deck = {
        "id": f"deck-{len(DECKS[project_id]) + 1}",
        "project_id": project_id,
        "pptx_uri": output,
        "outline_json": {"slides": slides, "audience": payload.audience, "tone": payload.tone},
        "version": len(DECKS[project_id]) + 1,
    }
    DECKS[project_id].append(deck)
    return deck
