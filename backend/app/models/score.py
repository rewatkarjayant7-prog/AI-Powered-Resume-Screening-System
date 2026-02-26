from sqlalchemy import Column, Integer, Text, ForeignKey, Float
from sqlalchemy.orm import relationship
from app.core.database import Base

class Score(Base):
    __tablename__ = "scores"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("job_descriptions.id"), nullable=False)
    resume_id = Column(Integer, ForeignKey("resumes.id"), nullable=False)
    
    similarity_score = Column(Float, nullable=False)
    explanation = Column(Text) # JSON or text explaining why they matched
    rejection_reason = Column(Text) # Explaining missing skills/why they might be rejected
    
    # Relationships
    resume = relationship("Resume", back_populates="scores")
    job = relationship("JobDescription")
