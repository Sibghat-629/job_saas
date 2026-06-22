"""
Multi-Agent System Configuration Guide
"""

# AGENT CONFIGURATION
AGENTS_CONFIG = {
    "jd_analyzer": {
        "role": "Job Description Analyzer",
        "goal": "Extract and understand key requirements from job descriptions",
        "backstory": "Expert HR analyst specializing in role requirements extraction and skill mapping",
        "tools": ["analyze_job_description"],
        "max_iterations": 5,
    },
    "resume_parser": {
        "role": "Resume Analyzer",
        "goal": "Parse and extract candidate experience, skills, and qualifications",
        "backstory": "Experienced recruiter who thoroughly evaluates candidate profiles",
        "tools": ["parse_resume"],
        "max_iterations": 5,
    },
    "matcher": {
        "role": "Candidate Matcher",
        "goal": "Evaluate fit between candidates and job requirements",
        "backstory": "Data-driven hiring specialist who uses advanced matching algorithms",
        "tools": ["match_candidate", "search_skills_database"],
        "max_iterations": 5,
        "allow_delegation": True,
    },
    "decision_engine": {
        "role": "Hiring Decision Maker",
        "goal": "Make objective hiring decisions based on candidate fit scores",
        "backstory": "Senior hiring manager with expertise in candidate evaluation",
        "tools": ["make_decision", "generate_reasoning"],
        "max_iterations": 5,
        "allow_delegation": True,
    },
    "interview_gen": {
        "role": "Interview Coordinator",
        "goal": "Generate tailored interview questions and assessment plans",
        "backstory": "Interview specialist who creates targeted assessment strategies",
        "tools": ["generate_interview_questions"],
        "max_iterations": 5,
    },
}

# WORKFLOW PROCESS
WORKFLOW_PROCESS = {
    "type": "hierarchical",  # or "sequential"
    "manager_agent": "decision_engine",
    "max_iterations": 15,
    "verbose": True,
}

# MCP TOOL DEFINITIONS
MCP_TOOLS = {
    "search_job_database": {
        "description": "Search and retrieve job postings from database",
        "required_params": ["query"],
        "optional_params": ["filters", "limit"],
    },
    "search_candidates": {
        "description": "Search candidate database by skills and experience",
        "required_params": ["skills"],
        "optional_params": ["min_experience", "location", "max_results"],
    },
    "send_notification": {
        "description": "Send email notifications to candidates and recruiters",
        "required_params": ["recipient", "subject", "template"],
        "optional_params": ["data", "cc", "bcc"],
    },
    "schedule_interview": {
        "description": "Schedule interview meetings with candidates",
        "required_params": ["candidate_id", "job_id", "date"],
        "optional_params": ["duration_minutes", "interviewer", "location"],
    },
}

# DECISION THRESHOLDS
DECISION_THRESHOLDS = {
    "SHORTLIST": {
        "min_score": 85,
        "skill_match_weight": 0.4,
        "experience_match_weight": 0.6,
    },
    "REVIEW": {
        "min_score": 70,
        "max_score": 84,
        "skill_match_weight": 0.4,
        "experience_match_weight": 0.6,
    },
    "REJECT": {
        "max_score": 69,
    },
}

# STREAMING CONFIGURATION
STREAMING_CONFIG = {
    "enabled": True,
    "backend": "websocket",  # or "sse"
    "update_interval": 0.5,  # seconds
    "buffer_size": 100,
}

# FALLBACK CONFIGURATION
FALLBACK_CONFIG = {
    "enabled": True,
    "use_traditional_logic": True,
    "log_failures": True,
}

# AGENT MODEL CONFIGURATION
LLM_CONFIG = {
    "provider": "openai",
    "model": "gpt-4",
    "temperature": 0.7,
    "max_tokens": 2000,
    "timeout": 30,
}

# Enable verbose logging for debugging
LOGGING_CONFIG = {
    "level": "INFO",
    "agents": True,
    "tools": True,
    "decisions": True,
}
