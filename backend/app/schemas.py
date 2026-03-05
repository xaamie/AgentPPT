from datetime import datetime
from typing import Literal, Optional
from pydantic import BaseModel, Field


class ProjectCreate(BaseModel):
    name: str
    owner: str


class Project(BaseModel):
    id: str
    name: str
    owner: str
    created_at: datetime


class SourceCreate(BaseModel):
    type: Literal["file", "youtube", "web", "audio", "video"]
    uri: str
    metadata: dict = Field(default_factory=dict)


class SpanRef(BaseModel):
    source_id: str
    page_range: Optional[str] = None
    timestamp_start: Optional[float] = None
    timestamp_end: Optional[float] = None
    quote: Optional[str] = None


class Claim(BaseModel):
    text: str
    citations: list[SpanRef] = Field(default_factory=list)


class Theme(BaseModel):
    name: str
    summary: str
    confidence: float = 0.75
    claims: list[Claim] = Field(default_factory=list)


class SynthesisResponse(BaseModel):
    project_id: str
    themes: list[Theme]
    contradictions: list[str] = Field(default_factory=list)
    open_questions: list[str] = Field(default_factory=list)


class DeckRequest(BaseModel):
    audience: Literal["Board", "Exec", "Technical", "Sales"] = "Exec"
    slide_count: Literal[5, 10, 15] = 10
    tone: Literal["neutral", "persuasive", "analytical"] = "analytical"
    citation_style: Literal["footnotes", "endnotes", "appendix-only"] = "footnotes"
