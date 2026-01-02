from pydantic import BaseModel
from typing import Any

class PDF_Chunk(BaseModel):
    id: str
    text: str
    metadata: dict[str, Any]
    source: str
    page_number: int

class RetrievedDocs(BaseModel):
    docs: list[dict[str, Any]]

class AdvancedRAGOutput(BaseModel):
    answer: str
    confidence_score: float
    sources: list[str]