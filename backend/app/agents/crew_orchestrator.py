from crewai import Agent, Task, Crew, Process
from crewai.tools import tool
from app.agents.jd_analyzer import JDAnalyzer
from app.agents.resume_parser import ResumeParser
from app.agents.matcher import CandidateMatcher as Matcher
from app.agents.decision_engine import DecisionEngine
from app.agents.interview_generator import InterviewGenerator
import json


class HiringAgentCrew:
    """Multi-agent system for AI-driven hiring pipeline with long-term memory."""

    def __init__(self, memory_manager=None):
        self.jd_analyzer = JDAnalyzer()
        self.resume_parser = ResumeParser()
        self.matcher = Matcher()
        self.decision_engine = DecisionEngine()
        self.interview_gen = InterviewGenerator()
        self.memory_manager = memory_manager  # Optional memory integration
        self.agents = self._setup_agents()

    def _setup_agents(self):
        """Create specialized agents for different hiring tasks."""
        
        jd_agent = Agent(
            role="Job Description Analyzer",
            goal="Extract and understand key requirements from job descriptions",
            backstory="Expert HR analyst specializing in role requirements extraction and skill mapping",
            tools=[self._analyze_job_tool],
            verbose=True,
            allow_delegation=False,
        )

        resume_agent = Agent(
            role="Resume Analyzer",
            goal="Parse and extract candidate experience, skills, and qualifications",
            backstory="Experienced recruiter who thoroughly evaluates candidate profiles",
            tools=[self._parse_resume_tool],
            verbose=True,
            allow_delegation=False,
        )

        matcher_agent = Agent(
            role="Candidate Matcher",
            goal="Evaluate fit between candidates and job requirements",
            backstory="Data-driven hiring specialist who uses advanced matching algorithms",
            tools=[self._match_candidate_tool],
            verbose=True,
            allow_delegation=True,
        )

        decision_agent = Agent(
            role="Hiring Decision Maker",
            goal="Make objective hiring decisions based on candidate fit scores",
            backstory="Senior hiring manager with expertise in candidate evaluation",
            tools=[self._make_decision_tool],
            verbose=True,
            allow_delegation=True,
        )

        interview_agent = Agent(
            role="Interview Coordinator",
            goal="Generate tailored interview questions and assessment plans",
            backstory="Interview specialist who creates targeted assessment strategies",
            tools=[self._generate_interview_tool],
            verbose=True,
            allow_delegation=False,
        )

        return {
            "jd": jd_agent,
            "resume": resume_agent,
            "matcher": matcher_agent,
            "decision": decision_agent,
            "interview": interview_agent,
        }

    @tool("Analyze Job Description")
    def _analyze_job_tool(self, job_description: str) -> dict:
        """Extract requirements from job description."""
        return self.jd_analyzer.analyze(job_description)

    @tool("Parse Resume")
    def _parse_resume_tool(self, resume_text: str) -> dict:
        """Extract candidate information from resume."""
        return self.resume_parser.parse(resume_text)

    @tool("Match Candidate")
    def _match_candidate_tool(self, candidate_profile: dict, job_requirements: dict) -> dict:
        """Score candidate fit against job requirements."""
        return self.matcher.match(candidate_profile, job_requirements)

    @tool("Make Hiring Decision")
    def _make_decision_tool(self, match_result: dict, candidate: dict, job: dict) -> dict:
        """Generate hiring decision and reasoning."""
        return self.decision_engine.decide(match_result, candidate, job)

    @tool("Generate Interview")
    def _generate_interview_tool(self, candidate: dict, job: dict) -> dict:
        """Create personalized interview questions."""
        return self.interview_gen.generate(candidate, job)

    def process_candidate(self, candidate_data: dict, job_data: dict):
        """Orchestrate multi-agent hiring workflow."""
        
        # Task 1: Analyze job description
        analyze_job_task = Task(
            description=f"Analyze this job description and extract key requirements: {job_data.get('description', '')}",
            expected_output="Structured job requirements with skills, seniority, and responsibilities",
            agent=self.agents["jd"],
        )

        # Task 2: Parse candidate resume
        parse_resume_task = Task(
            description=f"Parse and analyze this candidate resume: {candidate_data.get('resume', '')}",
            expected_output="Candidate profile with skills, experience, and qualifications",
            agent=self.agents["resume"],
        )

        # Task 3: Match candidate to job
        match_task = Task(
            description="Compare candidate profile against job requirements and provide match score",
            expected_output="Match score (0-100) with skill and experience breakdown",
            agent=self.agents["matcher"],
            depends_on=[analyze_job_task, parse_resume_task],
        )

        # Task 4: Make hiring decision
        decision_task = Task(
            description="Review match results and make objective hiring decision",
            expected_output="Hiring decision (SHORTLIST/REVIEW/REJECT) with clear reasoning",
            agent=self.agents["decision"],
            depends_on=[match_task],
        )

        # Task 5: Generate interview plan
        interview_task = Task(
            description="Create tailored interview questions based on candidate profile and job requirements",
            expected_output="Structured interview plan with targeted questions",
            agent=self.agents["interview"],
            depends_on=[analyze_job_task, parse_resume_task],
        )

        # Create crew with hierarchical process
        crew = Crew(
            agents=list(self.agents.values()),
            tasks=[analyze_job_task, parse_resume_task, match_task, decision_task, interview_task],
            process=Process.hierarchical,
            manager_agent=self.agents["decision"],
            verbose=True,
        )

        result = crew.kickoff()
        
        # Log to long-term memory if available
        if self.memory_manager:
            self._log_to_memory(candidate_data, job_data, result)
        
        return result

    def _log_to_memory(self, candidate_data: dict, job_data: dict, result: dict):
        """Store interaction and learnings in long-term memory."""
        try:
            # Log interaction for each agent
            for agent_name in ["jd_analyzer", "resume_parser", "matcher", "decision_engine", "interview_gen"]:
                self.memory_manager.log_interaction(
                    agent_name=agent_name,
                    interaction_type="candidate_evaluation",
                    input_data={
                        "job": job_data.get("title", ""),
                        "candidate": candidate_data.get("name", ""),
                    },
                    output_data=result.get(agent_name, {}),
                    task_id=candidate_data.get("id"),
                )
            
            # Store decision reasoning as memory
            if "decision_reasoning" in result:
                self.memory_manager.store_memory(
                    agent_name="decision_engine",
                    memory_type="decision_reasoning",
                    content=result.get("decision_reasoning", ""),
                    tags=["hiring_decision", result.get("decision", "").lower()],
                    related_entities=[candidate_data.get("id"), job_data.get("id")],
                )
        except Exception as e:
            print(f"Error logging to memory: {e}")


def create_hiring_crew(memory_manager=None):
    """Factory function for hiring crew with optional memory integration."""
    return HiringAgentCrew(memory_manager)
