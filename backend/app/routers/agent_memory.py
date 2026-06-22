"""API endpoints for agent memory and learning insights."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.agents.memory_manager import create_memory_manager

router = APIRouter(prefix="/api/agent-memory", tags=["agent-memory"])


@router.get("/health")
def system_health(db: Session = Depends(get_db)):
    """Get overall system health and agent performance."""
    memory_mgr = create_memory_manager(db)
    return memory_mgr.get_system_health()


@router.get("/agent/{agent_name}/performance")
def agent_performance(agent_name: str, db: Session = Depends(get_db)):
    """Get specific agent's performance metrics."""
    memory_mgr = create_memory_manager(db)
    return memory_mgr.get_agent_performance(agent_name)


@router.get("/agent/{agent_name}/history")
def agent_history(agent_name: str, limit: int = 50, db: Session = Depends(get_db)):
    """Get agent's interaction history."""
    memory_mgr = create_memory_manager(db)
    return {
        "agent": agent_name,
        "interactions": memory_mgr.get_agent_history(agent_name, limit),
    }


@router.get("/agent/{agent_name}/memory")
def agent_memory(
    agent_name: str,
    memory_type: str = None,
    limit: int = 10,
    db: Session = Depends(get_db),
):
    """Retrieve agent's stored memories."""
    memory_mgr = create_memory_manager(db)
    return {
        "agent": agent_name,
        "memories": memory_mgr.retrieve_memory(agent_name, memory_type, limit),
    }


@router.get("/agent/{agent_name}/learnings")
def agent_learnings(agent_name: str, db: Session = Depends(get_db)):
    """Get agent's discovered patterns and learnings."""
    memory_mgr = create_memory_manager(db)
    return {
        "agent": agent_name,
        "learnings": memory_mgr.get_agent_learnings(agent_name),
    }


@router.get("/context")
def get_context(db: Session = Depends(get_db)):
    """Get all contextual knowledge."""
    memory_mgr = create_memory_manager(db)
    return {"contexts": memory_mgr.get_all_contexts()}


@router.get("/context/{key}")
def get_context_item(key: str, db: Session = Depends(get_db)):
    """Get specific context by key."""
    memory_mgr = create_memory_manager(db)
    context = memory_mgr.get_context(key)
    if not context:
        raise HTTPException(status_code=404, detail="Context not found")
    return {"key": key, "context": context}


@router.post("/context/{key}")
def set_context(
    key: str,
    value: dict,
    relevance: str = "medium",
    source: str = None,
    ttl_days: int = None,
    db: Session = Depends(get_db),
):
    """Store new contextual knowledge."""
    memory_mgr = create_memory_manager(db)
    memory_mgr.set_context(key, value, relevance, source, ttl_days)
    return {"status": "stored", "key": key}


@router.get("/analytics/timeline")
def interaction_timeline(db: Session = Depends(get_db)):
    """Get timeline of all agent interactions."""
    memory_mgr = create_memory_manager(db)
    health = memory_mgr.get_system_health()
    return health
