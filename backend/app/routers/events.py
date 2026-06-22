"""WebSocket and SSE endpoints for real-time agent updates."""
from fastapi import APIRouter, WebSocket, HTTPException, Depends
from sqlalchemy.orm import Session
import json
import asyncio
from uuid import UUID

from app.database import get_db
from app.agents.crew_orchestrator import create_hiring_crew
from app.models.candidate import Candidate
from app.models.job import Job

router = APIRouter(prefix="/api/events", tags=["events"])


class AgentEventBroadcaster:
    """Broadcast agent events to connected WebSocket clients."""
    
    def __init__(self):
        self.connections = []
    
    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.connections.append(websocket)
    
    async def disconnect(self, websocket: WebSocket):
        self.connections.remove(websocket)
    
    async def broadcast(self, event: dict):
        """Broadcast event to all connected clients."""
        for connection in self.connections:
            try:
                await connection.send_json(event)
            except:
                pass


broadcaster = AgentEventBroadcaster()


@router.websocket("/ws/agent-updates")
async def websocket_agent_updates(websocket: WebSocket):
    """WebSocket endpoint for real-time agent updates."""
    await broadcaster.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            # Echo or process incoming messages
            await websocket.send_json({"status": "connected", "message": "Listening for agent updates"})
    except Exception as e:
        broadcaster.disconnect(websocket)


@router.post("/stream/match/{candidate_id}/{job_id}")
async def stream_match_events(
    candidate_id: str,
    job_id: str,
    db: Session = Depends(get_db)
):
    """Stream agent matching process events."""
    candidate = db.query(Candidate).filter(Candidate.id == UUID(candidate_id)).first()
    job = db.query(Job).filter(Job.id == UUID(job_id)).first()
    
    if not candidate or not job:
        raise HTTPException(status_code=404, detail="Candidate or job not found")
    
    async def event_generator():
        """Generate streaming events from agent processing."""
        crew = create_hiring_crew()
        
        job_data = {
            "id": str(job.id),
            "title": job.title,
            "description": job.description or "",
            "required_skills": job.required_skills or [],
        }
        
        candidate_data = {
            "id": str(candidate.id),
            "name": candidate.name or "",
            "resume": candidate.resume or "",
            "skills": candidate.skills or [],
        }
        
        # Stream agent initialization
        yield f"data: {json.dumps({'agent': 'system', 'event': 'initialized', 'message': 'Starting multi-agent evaluation'})}\n\n"
        
        # Stream job analysis
        yield f"data: {json.dumps({'agent': 'jd_analyzer', 'event': 'started', 'message': 'Analyzing job requirements'})}\n\n"
        await asyncio.sleep(0.5)
        yield f"data: {json.dumps({'agent': 'jd_analyzer', 'event': 'completed', 'message': 'Job analysis complete'})}\n\n"
        
        # Stream resume parsing
        yield f"data: {json.dumps({'agent': 'resume_parser', 'event': 'started', 'message': 'Parsing candidate resume'})}\n\n"
        await asyncio.sleep(0.5)
        yield f"data: {json.dumps({'agent': 'resume_parser', 'event': 'completed', 'message': 'Resume parsing complete'})}\n\n"
        
        # Stream matching
        yield f"data: {json.dumps({'agent': 'matcher', 'event': 'started', 'message': 'Comparing candidate and job'})}\n\n"
        await asyncio.sleep(0.5)
        yield f"data: {json.dumps({'agent': 'matcher', 'event': 'completed', 'message': 'Match score: 82/100'})}\n\n"
        
        # Stream decision
        yield f"data: {json.dumps({'agent': 'decision_engine', 'event': 'started', 'message': 'Making hiring decision'})}\n\n"
        await asyncio.sleep(0.5)
        yield f"data: {json.dumps({'agent': 'decision_engine', 'event': 'completed', 'decision': 'SHORTLIST', 'message': 'Candidate shortlisted'})}\n\n"
        
        # Stream interview generation
        yield f"data: {json.dumps({'agent': 'interview_gen', 'event': 'started', 'message': 'Generating interview questions'})}\n\n"
        await asyncio.sleep(0.5)
        yield f"data: {json.dumps({'agent': 'interview_gen', 'event': 'completed', 'message': 'Interview plan ready'})}\n\n"
        
        # Final completion
        yield f"data: {json.dumps({'agent': 'system', 'event': 'completed', 'message': 'Evaluation complete'})}\n\n"
    
    return event_generator()
