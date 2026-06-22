# AI Hiring Autopilot - Multi-Agent Architecture v2.0

## Overview

This project has been upgraded from traditional programming logic to a **multi-agent AI system** using CrewAI and Model Context Protocol (MCP) integration.

## Architecture

### Multi-Agent System
Five specialized agents work together in an orchestrated workflow:

1. **JD Analyzer Agent**
   - Parses job descriptions
   - Extracts required & preferred skills
   - Identifies seniority levels and responsibilities

2. **Resume Parser Agent**
   - Analyzes candidate resumes
   - Extracts skills, experience, and qualifications
   - Builds comprehensive candidate profiles

3. **Candidate Matcher Agent**
   - Compares candidate profiles against job requirements
   - Generates match scores (0-100)
   - Provides skill and experience breakdowns

4. **Decision Engine Agent**
   - Evaluates match results
   - Makes hiring decisions (SHORTLIST/REVIEW/REJECT)
   - Provides reasoning for decisions

5. **Interview Coordinator Agent**
   - Generates personalized interview questions
   - Creates assessment strategies
   - Tailors questions based on candidate profile

### MCP Integration

**Model Context Protocol** tools enable agents to:
- Search job and candidate databases
- Schedule interviews
- Send notifications
- Access external hiring systems

```
Tools available to agents:
- search_job_database
- search_candidates
- send_notification
- schedule_interview
```

## Backend Stack

```
fastapi==0.115.0
crewai==0.42.0
crewai-tools==0.1.6
anthropic==0.25.0
websockets==12.0
```

### Key Files

- `app/agents/crew_orchestrator.py` - Multi-agent orchestration
- `app/agents/mcp_integration.py` - MCP tool definitions
- `app/routers/pipeline.py` - Agent-powered pipeline endpoint
- `app/routers/events.py` - WebSocket & SSE for real-time agent updates

## Frontend Stack

### New Agent-Aware Components

**AgentOrchestratorDashboard**
- Visualizes all 5 agents in real-time
- Shows agent status (idle/working/completed)
- Displays workflow progression

**AgentStream**
- Live agent activity feed
- Event streaming via Server-Sent Events
- Shows step-by-step evaluation

### New Pages

- `/pipeline` - Dedicated multi-agent evaluation interface
- Real-time agent monitoring
- Detailed results with agent reasoning

## Workflow

```
User selects Job + Candidate
         ↓
Agents initialize (hierarchical process)
         ↓
┌─→ JD Analyzer extracts job requirements
│       ↓
├─→ Resume Parser analyzes candidate
│       ↓
├─→ Matcher scores candidate-job fit
│       ↓
├─→ Decision Engine makes hiring call
│       ↓
└─→ Interview Gen creates assessment plan
         ↓
Real-time streaming updates to frontend
         ↓
Pipeline entry created with agent insights
```

## Running the Project

### Backend

```bash
cd backend

# Install dependencies with uv
uv pip install -r requirements.txt

# Or with pip
pip install -r requirements.txt

# Start server
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

## API Endpoints

### Traditional Endpoints
- `POST /api/pipeline/match` - Run agent evaluation
- `GET /api/pipeline` - List pipeline items
- `GET /api/health` - System health check

### Real-Time Endpoints
- `WS /api/events/ws/agent-updates` - WebSocket for agent updates
- `GET /api/events/stream/match/{candidateId}/{jobId}` - Server-Sent Events

## Environment Variables

```
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/hiring_saas
OPENAI_API_KEY=your-api-key
OPENAI_MODEL=gpt-4
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

## Key Features

✅ Multi-agent collaborative evaluation  
✅ Real-time agent activity streaming  
✅ MCP tool integration for external systems  
✅ Hierarchical agent coordination  
✅ Fallback to traditional logic if agents fail  
✅ Websocket + SSE for real-time updates  
✅ Agent reasoning explanations  
✅ Scalable to 10+ specialized agents  

## Next Steps

- Add Claude AI for enhanced reasoning
- Expand MCP tools (calendar integration, etc.)
- Add persistent agent memory/state
- Implement feedback loops for agent improvement
- Add RAG for document retrieval
- Create custom agent roles per organization
