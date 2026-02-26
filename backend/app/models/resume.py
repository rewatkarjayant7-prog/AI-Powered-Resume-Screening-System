from sqlalchemy import Column, Integer, String, Text, ForeignKey, Float
from sqlalchemy.orm import relationship
from app.core.database import Base

class Resume(Base):
    __tablename__ = "resumes"

    id = Column(Integer, primary_key=True, index=True)
    candidate_name = Column(String, index=True)
    email = Column(String, index=True)
    phone = Column(String)
    extracted_text = Column(Text, nullable=False)
    file_path = Column(String, nullable=False) # Path to stored PDF/DOCX
    
    # Relationships
    scores = relationship("Score", back_populates="resume")
