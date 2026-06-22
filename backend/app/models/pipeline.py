import uuid
from datetime import datetime

from sqlalchemy import Column, String, Float, Text, DateTime, ForeignKey, JSON, Uuid

from app.database import Base


class Pipeline(Base):
    __tablename__ = "pipeline"

    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    job_id = Column(Uuid(as_uuid=True), ForeignKey("jobs.id"), nullable=False)
    candidate_id = Column(String, ForeignKey("candidates.id"), nullable=False)
    score = Column(Float, default=0.0)
    decision = Column(String(50), nullable=False)
    decision_reasoning = Column(Text)
    interview_questions = Column(JSON, nullable=True)
    email_content = Column(Text, nullable=True)
    status = Column(String(50), default="new")
    created_at = Column(DateTime, default=datetime.utcnow)
