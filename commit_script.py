import os
import subprocess
import time

def run_cmd(cmd):
    subprocess.run(cmd, shell=True, check=True)

# Groups of files/directories to commit separately
commits = [
    {"msg": "Initial commit: project architecture and requirements", "files": ["AGENTIC_ARCHITECTURE.md", "requirements.txt", ".gitignore"]},
    {"msg": "Add backend app core structure and config", "files": ["backend/app/__init__.py", "backend/app/config.py", "backend/app/database.py", "backend/app/main.py"]},
    {"msg": "Add Job model", "files": ["backend/app/models/job.py"]},
    {"msg": "Add Candidate model", "files": ["backend/app/models/candidate.py", "backend/app/models/__init__.py"]},
    {"msg": "Add Pipeline model", "files": ["backend/app/models/pipeline.py"]},
    {"msg": "Add Job schemas", "files": ["backend/app/schemas/job.py", "backend/app/schemas/__init__.py"]},
    {"msg": "Add Candidate schemas", "files": ["backend/app/schemas/candidate.py"]},
    {"msg": "Add Pipeline schemas", "files": ["backend/app/schemas/pipeline.py"]},
    {"msg": "Add jobs router endpoints", "files": ["backend/app/routers/jobs.py", "backend/app/routers/__init__.py"]},
    {"msg": "Add candidates router endpoints", "files": ["backend/app/routers/candidates.py"]},
    {"msg": "Add pipeline router endpoints", "files": ["backend/app/routers/pipeline.py"]},
    {"msg": "Implement JD analyzer agent", "files": ["backend/app/agents/jd_analyzer.py", "backend/app/agents/__init__.py"]},
    {"msg": "Implement Resume parser agent", "files": ["backend/app/agents/resume_parser.py"]},
    {"msg": "Implement Matcher agent", "files": ["backend/app/agents/matcher.py"]},
    {"msg": "Implement Decision Engine", "files": ["backend/app/agents/decision_engine.py"]},
    {"msg": "Implement Interview Generator", "files": ["backend/app/agents/interview_generator.py"]},
    {"msg": "Add Crew Orchestrator", "files": ["backend/app/agents/crew_orchestrator.py"]},
    {"msg": "Add Memory Manager agent", "files": ["backend/app/agents/memory_manager.py"]},
    {"msg": "Add Communication engine", "files": ["backend/app/agents/communication.py"]},
    {"msg": "Add MCP integration for external tools", "files": ["backend/app/agents/mcp_integration.py"]},
    {"msg": "Add database seeding script", "files": ["backend/seed_data.py"]},
    {"msg": "Initialize frontend config and Next.js setup", "files": ["frontend/package.json", "frontend/package-lock.json", "frontend/tsconfig.json", "frontend/tailwind.config.js", "frontend/postcss.config.js", "frontend/next.config.js", "frontend/next-env.d.ts"]},
    {"msg": "Add global styles", "files": ["frontend/styles/"]},
    {"msg": "Add frontend components", "files": ["frontend/components/"]},
    {"msg": "Add dashboard index page", "files": ["frontend/pages/index.tsx", "frontend/pages/_app.tsx"]},
    {"msg": "Add jobs and candidates pages", "files": ["frontend/pages/jobs/", "frontend/pages/candidates/"]},
    {"msg": "Add pipeline evaluation page", "files": ["frontend/pages/pipeline.tsx"]},
    {"msg": "Catch all remaining files", "files": ["."]}
]

for commit in commits:
    for f in commit["files"]:
        if os.path.exists(f) or f == ".":
            run_cmd(f'git add {f}')
    
    # Check if there's anything to commit
    status = subprocess.run("git status --porcelain", shell=True, capture_output=True, text=True)
    if status.stdout.strip():
        print(f'Committing: {commit["msg"]}')
        run_cmd(f'git commit -m "{commit["msg"]}"')
        time.sleep(1) # Ensure timestamps are different
    else:
        print(f'Skipped (no changes): {commit["msg"]}')

print("All commits created successfully!")
