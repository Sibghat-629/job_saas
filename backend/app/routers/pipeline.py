from uuid import UUID
import asyncio

from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.job import Job
from app.models.candidate import Candidate
from app.models.pipeline import Pipeline
from app.schemas.pipeline import MatchRequest, MatchResponse, PipelineItem
from app.agents.crew_orchestrator import create_hiring_crew
from app.agents.memory_manager import create_memory_manager
from app.agents.mcp_integration import create_mcp_integration
from app.agents.communication import CommunicationEngine

router = APIRouter(prefix="/api/pipeline", tags=["pipeline"])
mcp_integration = create_mcp_integration()
communicator = CommunicationEngine()


def get_hiring_crew(db: Session):
    """Get crew with memory manager integration."""
    memory_manager = create_memory_manager(db)
    return create_hiring_crew(memory_manager)



@router.post("/match", response_model=MatchResponse)
def match_candidate_to_job(req: MatchRequest, db: Session = Depends(get_db), bg_tasks: BackgroundTasks = BackgroundTasks()):
    """Use multi-agent crew to evaluate candidate-job fit with long-term memory."""
    job = db.query(Job).filter(Job.id == UUID(req.job_id)).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    candidate = db.query(Candidate).filter(Candidate.id == req.candidate_id).first()
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")

    job_data = {
        "id": str(job.id),
        "title": job.title,
        "company": job.company,
        "description": job.description or "",
        "required_skills": job.required_skills or [],
        "preferred_skills": job.preferred_skills or [],
        "seniority_level": job.seniority_level or "mid-level",
    }

    candidate_data = {
        "id": str(candidate.id),
        "name": candidate.name or "",
        "resume": candidate.resume_text or "",
        "skills": candidate.skills or [],
        "experience_years": candidate.experience_years or 0,
        "experience_roles": candidate.experience_roles or [],
        "projects": candidate.projects or [],
        "education": candidate.education or [],
        "tools": candidate.tools or [],
    }

    # Orchestrate multi-agent workflow with memory
    try:
        hiring_crew = get_hiring_crew(db)
        crew_result = hiring_crew.process_candidate(candidate_data, job_data)
        
        # Extract results from crew execution
        score = crew_result.get("match_score", 75)
        decision = crew_result.get("decision", "REVIEW")
        reasoning = crew_result.get("reasoning", "Evaluated by AI agents")
        interview_questions = crew_result.get("interview_questions", [])
        
    except Exception as e:
        # Fallback to default agents if crew fails
        from app.agents.matcher import Matcher
        from app.agents.decision_engine import DecisionEngine
        from app.agents.interview_generator import InterviewGenerator
        
        matcher = Matcher()
        decider = DecisionEngine()
        interviewer = InterviewGenerator()
        
        match_result = matcher.match(candidate_data, job_data)
        decision_result = decider.decide(match_result, candidate_data, job_data)
        
        score = match_result.get("score", 0)
        decision = decision_result["decision"]
        reasoning = decision_result["reasoning"]
        interview_questions = interviewer.generate(candidate_data, job_data)

    email = communicator.generate(decision, candidate_data, job_data)

    pipeline_entry = Pipeline(
        job_id=job.id,
        candidate_id=candidate.id,
        score=score,
        decision=decision,
        decision_reasoning=reasoning,
        interview_questions=interview_questions,
        email_content=email,
        status="completed",
    )
    db.add(pipeline_entry)
    db.commit()
    db.refresh(pipeline_entry)

    return MatchResponse(
        job_id=pipeline_entry.job_id,
        candidate_id=pipeline_entry.candidate_id,
        score=pipeline_entry.score,
        decision=pipeline_entry.decision,
        decision_reasoning=pipeline_entry.decision_reasoning,
        interview_questions=pipeline_entry.interview_questions,
        email_content=pipeline_entry.email_content,
    )



@router.get("/", response_model=list[PipelineItem])
def list_pipeline(db: Session = Depends(get_db)):
    return db.query(Pipeline).order_by(Pipeline.created_at.desc()).all()


@router.get("/{pipeline_id}", response_model=PipelineItem)
def get_pipeline_item(pipeline_id: UUID, db: Session = Depends(get_db)):
    item = db.query(Pipeline).filter(Pipeline.id == pipeline_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Pipeline entry not found")
    return item
