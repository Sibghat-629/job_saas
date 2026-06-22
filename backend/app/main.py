from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import jobs, candidates, pipeline, events, agent_memory

app = FastAPI(
    title="AI Hiring Autopilot",
    description="B2B SaaS Multi-Agent AI HR System with MCP Integration & Long-Term Memory",
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(jobs.router)
app.include_router(candidates.router)
app.include_router(pipeline.router)
app.include_router(events.router)
app.include_router(agent_memory.router)


@app.get("/api/health")
def health_check():
    return {
        "status": "ok",
        "service": "AI Hiring Autopilot",
        "version": "2.0.0",
        "agents": ["jd_analyzer", "resume_parser", "matcher", "decision_engine", "interview_generator"],
        "mcp_enabled": True,
        "long_term_memory": True,
    }

