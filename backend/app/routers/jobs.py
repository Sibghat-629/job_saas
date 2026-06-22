from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.job import Job
from app.schemas.job import JobCreate, JobResponse
from app.agents.jd_analyzer import JDAnalyzer

router = APIRouter(prefix="/api/jobs", tags=["jobs"])
analyzer = JDAnalyzer()


@router.post("/", response_model=JobResponse)
def create_job(job_data: JobCreate, db: Session = Depends(get_db)):
    analysis = analyzer.analyze(job_data.description)
    job = Job(
        title=job_data.title,
        company=job_data.company,
        description=job_data.description,
        required_skills=analysis["required_skills"],
        preferred_skills=analysis["preferred_skills"],
        seniority_level=analysis["seniority_level"],
        responsibilities=analysis["responsibilities"],
    )
    db.add(job)
    db.commit()
    db.refresh(job)
    return job


@router.get("/", response_model=list[JobResponse])
def list_jobs(db: Session = Depends(get_db)):
    return db.query(Job).order_by(Job.created_at.desc()).all()


@router.get("/{job_id}", response_model=JobResponse)
def get_job(job_id: UUID, db: Session = Depends(get_db)):
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job
