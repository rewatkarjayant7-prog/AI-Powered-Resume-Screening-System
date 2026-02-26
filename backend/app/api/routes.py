from fastapi import APIRouter
from app.api.endpoints import auth, users, jobs, resumes

router = APIRouter()

router.include_router(auth.router, prefix="/auth", tags=["auth"])
router.include_router(users.router, prefix="/users", tags=["users"])
router.include_router(jobs.router, prefix="/jobs", tags=["jobs"])
router.include_router(resumes.router, prefix="/resumes", tags=["resumes"])
