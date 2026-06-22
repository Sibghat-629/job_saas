import uuid
from datetime import datetime
from sqlalchemy import Column, String, Text, DateTime, JSON, Integer, Float

from app.database import Base


class AgentMemory(Base):
    """Persistent agent memory and knowledge base."""
    __tablename__ = "agent_memory"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    agent_name = Column(String(100), nullable=False)  # JD Analyzer, Matcher, etc.
    memory_type = Column(String(50), nullable=False)  # "insight", "pattern", "feedback", "error"
    content = Column(Text, nullable=False)  # The actual memory content
    embedding = Column(JSON, nullable=True)  # Vector embedding for semantic search
    relevance_score = Column(Float, default=0.0)
    tags = Column(JSON, default=list)  # ["skill-matching", "senior-role", etc.]
    related_entities = Column(JSON, default=list)  # Links to candidates/jobs
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class AgentInteraction(Base):
    """Track agent interactions and conversations."""
    __tablename__ = "agent_interactions"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    agent_name = Column(String(100), nullable=False)
    interaction_type = Column(String(50), nullable=False)  # "candidate_match", "job_analysis", "decision", etc.
    input_data = Column(JSON, nullable=False)  # What the agent received
    output_data = Column(JSON, nullable=False)  # What the agent produced
    reasoning = Column(Text, nullable=True)  # Agent's reasoning
    confidence_score = Column(Float, default=0.0)
    performance_metric = Column(Float, nullable=True)  # How well did the agent do?
    feedback = Column(Text, nullable=True)  # Human feedback on this decision
    task_id = Column(String, nullable=True)  # Link to pipeline/job evaluation
    created_at = Column(DateTime, default=datetime.utcnow)


class AgentLearning(Base):
    """Agent learning patterns and improvements."""
    __tablename__ = "agent_learning"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    agent_name = Column(String(100), nullable=False)
    pattern_description = Column(Text, nullable=False)  # e.g., "Skills with Java correlate with higher match"
    frequency = Column(Integer, default=1)  # How many times observed
    success_rate = Column(Float, default=0.0)  # % of times this pattern led to good decisions
    data_points = Column(JSON, default=list)  # Examples of this pattern
    suggested_adjustment = Column(Text, nullable=True)  # How to use this learning
    is_active = Column(String, default="active")  # "active", "inactive", "testing"
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class AgentContext(Base):
    """Contextual knowledge for agents (long-term context)."""
    __tablename__ = "agent_context"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    key = Column(String(255), nullable=False, unique=True)  # e.g., "market_trends", "skill_demand"
    value = Column(JSON, nullable=False)  # Structured context data
    relevance = Column(String(50), nullable=False)  # "high", "medium", "low"
    source = Column(String(100), nullable=True)  # Where this came from
    expiry_at = Column(DateTime, nullable=True)  # When this context becomes stale
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
