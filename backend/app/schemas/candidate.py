from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class CandidateCreate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    resume_text: str


class CandidateResponse(BaseModel):
    id: str
    name: Optional[str] = None
    email: Optional[str] = None
    skills: list
    experience_years: int
    experience_roles: list
    education: list
    projects: list
    tools: list
    created_at: datetime

    class Config:
        from_attributes = True
