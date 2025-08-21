from pydantic import BaseModel
from typing import List

class ScoreItem(BaseModel):
    itineraryId: int
    score: float

class CompatibilityScore(BaseModel):
    score: List[ScoreItem]
