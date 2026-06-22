# AI Hiring Autopilot
A modern SaaS platform that leverages a **multi-agent AI system** using CrewAI and Model Context Protocol (MCP) integration to automate the hiring pipeline. This project uses a FastAPI backend and a Next.js/Tailwind frontend.
## 🚀 Features
- **Multi-Agent Collaborative Evaluation**: Five specialized AI agents (JD Analyzer, Resume Parser, Candidate Matcher, Decision Engine, and Interview Coordinator) work together to process and evaluate candidates.
- **Real-Time Agent Streaming**: Live streaming of agent activities and progression to the frontend via WebSockets and Server-Sent Events (SSE).
- **Model Context Protocol (MCP)**: Integrations that enable agents to access databases, schedule interviews, and more.
- **Modern Dashboard**: Visually rich dashboard built with Next.js, displaying agent statuses, workflow progressions, and detailed matching insights.
## 🏗️ Architecture
- **Backend**: Built with FastAPI, CrewAI, Anthropic/OpenAI integrations, and WebSockets.
- **Frontend**: Built with Next.js, React, TailwindCSS, and custom Agent UI components.
- **Database**: PostgreSQL (configurable via `DATABASE_URL`).
## ⚙️ Getting Started
### Prerequisites
- Node.js & npm
- Python 3.10+
- PostgreSQL
- API keys for OpenAI/Anthropic
### Running the Backend
1. Navigate to the `backend` directory:
   ```bash
   cd backend
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up environment variables in a `.env` file:
   ```env
   DATABASE_URL=postgresql://user:password@localhost:5432/hiring_saas
   OPENAI_API_KEY=your-api-key
   OPENAI_MODEL=gpt-4
   EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
   ```
4. Start the server:
   ```bash
   uvicorn app.main:app --reload
   ```
### Running the Frontend
1. Navigate to the `frontend` directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```
## 🤖 The AI Agents
1. **JD Analyzer**: Parses job descriptions and extracts requirements.
2. **Resume Parser**: Analyzes candidate resumes to build comprehensive profiles.
3. **Candidate Matcher**: Scores candidate profiles against job requirements.
4. **Decision Engine**: Evaluates matches and makes hiring decisions (e.g., Shortlist, Reject).
5. **Interview Coordinator**: Generates tailored interview questions based on the candidate's profile.
## 📄 Documentation
For a more detailed breakdown of the internal architecture and agent orchestration, please see [AGENTIC_ARCHITECTURE.md](./AGENTIC_ARCHITECTURE.md).
## 📄 License
MIT
