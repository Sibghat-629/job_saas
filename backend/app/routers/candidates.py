from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.candidate import Candidate
from app.schemas.candidate import CandidateCreate, CandidateResponse
from app.agents.resume_parser import ResumeParser

router = APIRouter(prefix="/api/candidates", tags=["candidates"])
parser = ResumeParser()


@router.post("/", response_model=CandidateResponse)
def create_candidate(data: CandidateCreate, db: Session = Depends(get_db)):
    parsed = parser.parse(data.resume_text)
    candidate = Candidate(
        name=parsed["name"] or data.name,
        email=parsed["email"] or data.email,
        phone=parsed["phone"],
        resume_text=data.resume_text,
        skills=parsed["skills"],
        experience_years=parsed["experience_years"],
        experience_roles=parsed["experience_roles"],
        education=parsed["education"],
        projects=parsed["projects"],
        tools=parsed["tools"],
    )
    db.add(candidate)
    db.commit()
    db.refresh(candidate)
    return candidate


@router.get("/", response_model=list[CandidateResponse])
def list_candidates(db: Session = Depends(get_db)):
    return db.query(Candidate).order_by(Candidate.created_at.desc()).all()


@router.get("/{candidate_id}", response_model=CandidateResponse)
def get_candidate(candidate_id: str, db: Session = Depends(get_db)):
    candidate = db.query(Candidate).filter(Candidate.id == candidate_id).first()
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return candidate
