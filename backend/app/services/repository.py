from datetime import datetime
from uuid import uuid4

PROJECTS: dict[str, dict] = {}
SOURCES: dict[str, list[dict]] = {}
SYNTHESIS: dict[str, dict] = {}
DECKS: dict[str, list[dict]] = {}


def create_project(name: str, owner: str) -> dict:
    project_id = str(uuid4())
    project = {
        "id": project_id,
        "name": name,
        "owner": owner,
        "created_at": datetime.utcnow(),
    }
    PROJECTS[project_id] = project
    SOURCES[project_id] = []
    DECKS[project_id] = []
    return project


def add_source(project_id: str, source_type: str, uri: str, metadata: dict) -> dict:
    source = {
        "id": str(uuid4()),
        "project_id": project_id,
        "type": source_type,
        "uri": uri,
        "metadata": metadata,
        "status": "ready",
    }
    SOURCES.setdefault(project_id, []).append(source)
    return source
