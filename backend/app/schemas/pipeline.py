from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class MatchRequest(BaseModel):
    job_id: str
    candidate_id: str


class MatchResponse(BaseModel):
    job_id: UUID
    candidate_id: str
    score: float
    decision: str
    decision_reasoning: str
    interview_questions: Optional[list] = None
    email_content: Optional[str] = None

    class Config:
        from_attributes = True


class PipelineItem(BaseModel):
    id: UUID
    job_id: UUID
    candidate_id: str
    score: float
    decision: str
    decision_reasoning: Optional[str] = None
    interview_questions: Optional[list] = None
    email_content: Optional[str] = None
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
