import numpy as np

from app.config import settings


class CandidateMatcher:
    """Match candidates to jobs using skill overlap and experience relevance."""

    def match(self, candidate: dict, job_analysis: dict) -> dict:
        job_skills = set(job_analysis.get("required_skills", []) + job_analysis.get("preferred_skills", []))
        candidate_skills = set(candidate.get("skills", []))

        if not job_skills:
            return {"score": 0.0, "skill_match": 0.0, "experience_match": 0.0, "project_match": 0.0}

        skill_match = self._compute_skill_match(job_analysis, candidate_skills)
        experience_match = self._compute_experience_match(job_analysis, candidate)
        project_match = self._compute_project_match(candidate)

        weights = {"skill": 0.5, "experience": 0.3, "project": 0.2}
        total_score = (
            weights["skill"] * skill_match +
            weights["experience"] * experience_match +
            weights["project"] * project_match
        )

        total_score = max(0.0, min(100.0, round(total_score, 1)))

        return {
            "score": total_score,
            "skill_match": round(skill_match, 1),
            "experience_match": round(experience_match, 1),
            "project_match": round(project_match, 1),
        }

    def _compute_skill_match(self, job: dict, candidate_skills: set) -> float:
        required = set(job.get("required_skills", []))
        preferred = set(job.get("preferred_skills", []))

        if required:
            required_overlap = len(required & candidate_skills) / len(required)
        else:
            required_overlap = 0

        if preferred:
            preferred_overlap = len(preferred & candidate_skills) / len(preferred)
        else:
            preferred_overlap = 0

        raw = 0.7 * required_overlap + 0.3 * preferred_overlap
        return raw * 100

    def _compute_experience_match(self, job: dict, candidate: dict) -> float:
        candidate_years = candidate.get("experience_years", 0)
        seniority = job.get("seniority_level", "mid-level")

        expected_years = {
            "internship": 0,
            "junior": 2,
            "mid-level": 4,
            "senior": 6,
        }.get(seniority, 4)

        if candidate_years >= expected_years:
            return 100.0
        elif candidate_years > 0:
            return (candidate_years / expected_years) * 100
        return 0.0

    def _compute_project_match(self, candidate: dict) -> float:
        projects = candidate.get("projects", [])
        if not projects:
            return 0.0
        quality = min(len(projects) / 3, 1.0)
        return quality * 100
