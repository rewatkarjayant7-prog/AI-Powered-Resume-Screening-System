from sqlalchemy import Column, Integer, String, Text
from app.core.database import Base

class JobDescription(Base):
    __tablename__ = "job_descriptions"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    description = Column(Text, nullable=False)
    skills_required = Column(Text) # Comma separated or JSON string
    experience_required = Column(String)
