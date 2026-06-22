from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class JobCreate(BaseModel):
    title: str
    company: str
    description: str


class JobResponse(BaseModel):
    id: UUID
    title: str
    company: str
    description: str
    required_skills: list
    preferred_skills: list
    seniority_level: Optional[str] = None
    responsibilities: list
    created_at: datetime

    class Config:
        from_attributes = True
