from pydantic import BaseModel
from typing import Optional

class JobDescriptionBase(BaseModel):
    title: str
    description: str
    skills_required: Optional[str] = None
    experience_required: Optional[str] = None

class JobDescriptionCreate(JobDescriptionBase):
    pass

class JobDescriptionUpdate(JobDescriptionBase):
    pass

class JobDescriptionInDB(JobDescriptionBase):
    id: int

    class Config:
        from_attributes = True

class JobDescription(JobDescriptionInDB):
    pass
