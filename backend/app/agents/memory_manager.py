"""Agent Long-Term Memory Management System."""
from typing import Any, Dict, List, Optional
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import and_, desc

from app.models.agent_memory import (
    AgentMemory,
    AgentInteraction,
    AgentLearning,
    AgentContext,
)


class AgentMemoryManager:
    """Manage persistent agent memory across sessions."""

    def __init__(self, db: Session):
        self.db = db

    # ========== MEMORY STORAGE ==========

    def store_memory(
        self,
        agent_name: str,
        memory_type: str,  # "insight", "pattern", "feedback", "error"
        content: str,
        tags: Optional[List[str]] = None,
        embedding: Optional[List[float]] = None,
        related_entities: Optional[List[str]] = None,
    ) -> str:
        """Store new agent memory."""
        memory = AgentMemory(
            agent_name=agent_name,
            memory_type=memory_type,
            content=content,
            tags=tags or [],
            embedding=embedding,
            related_entities=related_entities or [],
            relevance_score=0.8,  # Default confidence
        )
        self.db.add(memory)
        self.db.commit()
        return memory.id

    def retrieve_memory(
        self,
        agent_name: str,
        memory_type: Optional[str] = None,
        limit: int = 10,
    ) -> List[Dict[str, Any]]:
        """Retrieve agent's past memories."""
        query = self.db.query(AgentMemory).filter(
            AgentMemory.agent_name == agent_name
        )
        
        if memory_type:
            query = query.filter(AgentMemory.memory_type == memory_type)
        
        memories = query.order_by(desc(AgentMemory.created_at)).limit(limit).all()
        return [
            {
                "id": m.id,
                "type": m.memory_type,
                "content": m.content,
                "tags": m.tags,
                "relevance": m.relevance_score,
                "created": m.created_at.isoformat(),
            }
            for m in memories
        ]

    # ========== INTERACTION TRACKING ==========

    def log_interaction(
        self,
        agent_name: str,
        interaction_type: str,
        input_data: Dict[str, Any],
        output_data: Dict[str, Any],
        reasoning: Optional[str] = None,
        confidence: float = 0.0,
        task_id: Optional[str] = None,
    ) -> str:
        """Log an agent's interaction for later learning."""
        interaction = AgentInteraction(
            agent_name=agent_name,
            interaction_type=interaction_type,
            input_data=input_data,
            output_data=output_data,
            reasoning=reasoning,
            confidence_score=confidence,
            task_id=task_id,
        )
        self.db.add(interaction)
        self.db.commit()
        return interaction.id

    def get_agent_history(
        self,
        agent_name: str,
        limit: int = 50,
    ) -> List[Dict[str, Any]]:
        """Get agent's interaction history."""
        interactions = (
            self.db.query(AgentInteraction)
            .filter(AgentInteraction.agent_name == agent_name)
            .order_by(desc(AgentInteraction.created_at))
            .limit(limit)
            .all()
        )
        return [
            {
                "id": i.id,
                "type": i.interaction_type,
                "confidence": i.confidence_score,
                "output": i.output_data,
                "reasoning": i.reasoning,
                "created": i.created_at.isoformat(),
            }
            for i in interactions
        ]

    # ========== LEARNING & PATTERNS ==========

    def store_learning(
        self,
        agent_name: str,
        pattern_description: str,
        success_rate: float,
        data_points: Optional[List[Dict]] = None,
        suggested_adjustment: Optional[str] = None,
    ) -> str:
        """Store discovered pattern/learning."""
        learning = AgentLearning(
            agent_name=agent_name,
            pattern_description=pattern_description,
            success_rate=success_rate,
            data_points=data_points or [],
            suggested_adjustment=suggested_adjustment,
        )
        self.db.add(learning)
        self.db.commit()
        return learning.id

    def get_agent_learnings(
        self,
        agent_name: str,
        is_active: str = "active",
    ) -> List[Dict[str, Any]]:
        """Get agent's discovered learnings."""
        learnings = (
            self.db.query(AgentLearning)
            .filter(
                and_(
                    AgentLearning.agent_name == agent_name,
                    AgentLearning.is_active == is_active,
                )
            )
            .order_by(desc(AgentLearning.success_rate))
            .all()
        )
        return [
            {
                "id": l.id,
                "pattern": l.pattern_description,
                "success_rate": l.success_rate,
                "frequency": l.frequency,
                "suggestion": l.suggested_adjustment,
            }
            for l in learnings
        ]

    def update_learning_success(self, learning_id: str, new_success_rate: float):
        """Update learning success rate based on feedback."""
        learning = self.db.query(AgentLearning).filter(AgentLearning.id == learning_id).first()
        if learning:
            learning.success_rate = new_success_rate
            learning.frequency += 1
            self.db.commit()

    # ========== CONTEXT MANAGEMENT ==========

    def set_context(
        self,
        key: str,
        value: Dict[str, Any],
        relevance: str = "medium",
        source: Optional[str] = None,
        ttl_days: Optional[int] = None,
    ) -> str:
        """Store contextual knowledge."""
        expiry = None
        if ttl_days:
            expiry = datetime.utcnow() + timedelta(days=ttl_days)

        # Check if context exists
        existing = self.db.query(AgentContext).filter(AgentContext.key == key).first()
        if existing:
            existing.value = value
            existing.relevance = relevance
            existing.expiry_at = expiry
            existing.updated_at = datetime.utcnow()
        else:
            context = AgentContext(
                key=key,
                value=value,
                relevance=relevance,
                source=source,
                expiry_at=expiry,
            )
            self.db.add(context)

        self.db.commit()
        return key

    def get_context(self, key: str) -> Optional[Dict[str, Any]]:
        """Retrieve contextual knowledge."""
        context = self.db.query(AgentContext).filter(AgentContext.key == key).first()
        
        if not context:
            return None
        
        # Check if expired
        if context.expiry_at and context.expiry_at < datetime.utcnow():
            self.db.delete(context)
            self.db.commit()
            return None
        
        return {
            "value": context.value,
            "relevance": context.relevance,
            "source": context.source,
            "updated": context.updated_at.isoformat(),
        }

    def get_all_contexts(self, relevance: Optional[str] = None) -> Dict[str, Any]:
        """Get all active contextual knowledge."""
        query = self.db.query(AgentContext)
        
        if relevance:
            query = query.filter(AgentContext.relevance == relevance)
        
        contexts = query.all()
        result = {}
        for c in contexts:
            if not c.expiry_at or c.expiry_at >= datetime.utcnow():
                result[c.key] = c.value
        
        return result

    # ========== ANALYTICS & INSIGHTS ==========

    def get_agent_performance(self, agent_name: str) -> Dict[str, Any]:
        """Get agent's performance metrics."""
        interactions = (
            self.db.query(AgentInteraction)
            .filter(AgentInteraction.agent_name == agent_name)
            .all()
        )
        
        if not interactions:
            return {"agent": agent_name, "interactions": 0}
        
        total = len(interactions)
        avg_confidence = sum(i.confidence_score for i in interactions) / total
        
        learnings = self.get_agent_learnings(agent_name)
        avg_learning_success = (
            sum(l["success_rate"] for l in learnings) / len(learnings)
            if learnings
            else 0.0
        )
        
        return {
            "agent": agent_name,
            "total_interactions": total,
            "avg_confidence": round(avg_confidence, 3),
            "learnings_discovered": len(learnings),
            "avg_learning_success": round(avg_learning_success, 3),
            "last_interaction": interactions[-1].created_at.isoformat(),
        }

    def get_system_health(self) -> Dict[str, Any]:
        """Get overall system health."""
        agents = (
            self.db.query(AgentInteraction.agent_name)
            .distinct()
            .all()
        )
        
        return {
            "active_agents": len(agents),
            "total_interactions": self.db.query(AgentInteraction).count(),
            "total_memories": self.db.query(AgentMemory).count(),
            "total_learnings": self.db.query(AgentLearning).count(),
            "agent_performances": [
                self.get_agent_performance(a[0]) for a in agents
            ],
        }


def create_memory_manager(db: Session) -> AgentMemoryManager:
    """Factory function for memory manager."""
    return AgentMemoryManager(db)
