import uuid
from datetime import datetime

from sqlalchemy import Column, String, Text, DateTime, JSON, Integer

from app.database import Base


class Candidate(Base):
    __tablename__ = "candidates"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String(255), nullable=True)
    email = Column(String(255), nullable=True)
    phone = Column(String(50), nullable=True)
    resume_text = Column(Text, nullable=False)
    skills = Column(JSON, default=list)
    experience_years = Column(Integer, default=0)
    experience_roles = Column(JSON, default=list)
    education = Column(JSON, default=list)
    projects = Column(JSON, default=list)
    tools = Column(JSON, default=list)
    embedding = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
