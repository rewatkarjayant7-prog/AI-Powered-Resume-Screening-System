import os
import shutil
from typing import List
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from app.api import deps
from app.schemas.resume import Resume
from app.schemas.score import Score
from app.models.resume import Resume as ResumeModel
from app.models.job import JobDescription as JobModel
from app.models.score import Score as ScoreModel
from app.models.user import User
from app.utils.extractors import extract_text
from app.services.nlp_service import calculate_similarity, extract_missing_skills

router = APIRouter()
UPLOAD_DIR = "uploads"

# Ensure upload dir exists
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload/{job_id}", response_model=Score)
async def upload_resume_and_score(
    job_id: int,
    candidate_name: str = Form(...),
    email: str = Form(None),
    phone: str = Form(None),
    file: UploadFile = File(...),
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_active_user)
):
    """Upload a resume, extract text, score against a JD, and save to DB."""
    # Check if job exists
    job = db.query(JobModel).filter(JobModel.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job description not found")

    # Save file to disk
    file_extension = os.path.splitext(file.filename)[1]
    safe_filename = f"{candidate_name.replace(' ', '_')}_{job_id}{file_extension}"
    file_path = os.path.join(UPLOAD_DIR, safe_filename)
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract text
    extracted_text = extract_text(file_path, file.filename)
    if not extracted_text:
        raise HTTPException(status_code=400, detail="Could not extract text from the provided file.")

    # Save Resume to DB
    db_resume = ResumeModel(
        candidate_name=candidate_name,
        email=email,
        phone=phone,
        extracted_text=extracted_text,
        file_path=file_path
    )
    db.add(db_resume)
    db.commit()
    db.refresh(db_resume)

    # Calculate NLP Score
    similarity_score = calculate_similarity(extracted_text, job.description)
    explanation = f"Calculated TF-IDF Cosine Similarity matched {similarity_score}% against job '{job.title}'."

    # Extract missing skills
    missing_skills = extract_missing_skills(extracted_text, job.description)
    rejection_reason = None
    if missing_skills:
        rejection_reason = "Missing key skills/terms from Resume: " + ", ".join(missing_skills)

    # Save Score to DB
    db_score = ScoreModel(
        job_id=job.id,
        resume_id=db_resume.id,
        similarity_score=similarity_score,
        explanation=explanation,
        rejection_reason=rejection_reason
    )
    db.add(db_score)
    db.commit()
    db.refresh(db_score)

    return db_score

@router.get("/job/{job_id}/ranked", response_model=List[dict])
def get_ranked_candidates(
    job_id: int,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_active_user)
):
    """Get all candidates ranked for a specific job."""
    scores = db.query(ScoreModel, ResumeModel).join(ResumeModel).filter(ScoreModel.job_id == job_id).order_by(ScoreModel.similarity_score.desc()).all()
    
    ranked_list = []
    for score, resume in scores:
        ranked_list.append({
            "score_id": score.id,
            "resume_id": resume.id,
            "candidate_name": resume.candidate_name,
            "email": resume.email,
            "phone": resume.phone,
            "similarity_score": score.similarity_score,
            "explanation": score.explanation,
            "rejection_reason": score.rejection_reason,
            "file_path": resume.file_path
        })
    return ranked_list
