from pydantic import BaseModel
from typing import Optional

class ScoreBase(BaseModel):
    job_id: int
    resume_id: int
    similarity_score: float
    explanation: Optional[str] = None
    rejection_reason: Optional[str] = None

class ScoreCreate(ScoreBase):
    pass

class ScoreInDBBase(ScoreBase):
    id: int

    class Config:
        from_attributes = True

class Score(ScoreInDBBase):
    pass
