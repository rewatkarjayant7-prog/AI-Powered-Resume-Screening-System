from pydantic import BaseModel
from typing import Optional, List

class ResumeBase(BaseModel):
    candidate_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    extracted_text: str
    file_path: str

class ResumeCreate(ResumeBase):
    pass

class ResumeInDBBase(ResumeBase):
    id: int

    class Config:
        from_attributes = True

class Resume(ResumeInDBBase):
    pass
