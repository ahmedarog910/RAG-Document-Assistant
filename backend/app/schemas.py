
from pydantic import BaseModel, Field
from typing import List

class QueryRequest(BaseModel):
    question: str = Field(..., min_length=2, max_length=1000)
    top_k: int = Field(default=3, ge=1, le=10)

class QueryResponse(BaseModel):
    question: str
    answer: str
    sources: List[str]

class HealthResponse(BaseModel):
    status: str
    document_count: int
    model: str
