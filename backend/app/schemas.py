from pydantic import BaseModel, Field
from typing import Literal

class SolveRequest(BaseModel):
    problem: str = Field(min_length=1, max_length=12000)
    domain: Literal["auto", "math", "programming", "science", "business", "general"] = "auto"

class SolveResponse(BaseModel):
    id: int | None = None
    domain: str
    answer: str
    steps: list[str] = []
    engine: str
    verified: bool = False
    note: str | None = None

class HealthResponse(BaseModel):
    status: str
    app: str
