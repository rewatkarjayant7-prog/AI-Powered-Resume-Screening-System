from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api import deps
from app.schemas.job import JobDescription, JobDescriptionCreate
from app.models.job import JobDescription as JobModel
from app.models.user import User

router = APIRouter()

@router.post("/", response_model=JobDescription)
def create_job(
    job_in: JobDescriptionCreate,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_active_user)
):
    """Create a new job description."""
    db_job = JobModel(**job_in.model_dump())
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    return db_job

@router.get("/", response_model=List[JobDescription])
def read_jobs(
    skip: int = 0, limit: int = 100,
    db: Session = Depends(deps.get_db),
):
    """Retrieve all job descriptions."""
    jobs = db.query(JobModel).offset(skip).limit(limit).all()
    return jobs

@router.get("/{job_id}", response_model=JobDescription)
def read_job(
    job_id: int,
    db: Session = Depends(deps.get_db),
):
    """Retrieve a specific job description."""
    job = db.query(JobModel).filter(JobModel.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job description not found")
    return job
