import re
from typing import Optional

from app.config import settings


class ResumeParser:
    """Extract structured information from raw CV text."""

    SKILL_KEYWORDS = [
        "python", "javascript", "typescript", "java", "c++", "c#", "go", "rust",
        "react", "angular", "vue", "node", "express", "django", "flask", "fastapi",
        "sql", "postgresql", "mysql", "mongodb", "redis", "docker", "kubernetes",
        "aws", "gcp", "azure", "git", "linux", "rest", "graphql", "api",
        "machine learning", "deep learning", "nlp", "computer vision",
        "tensorflow", "pytorch", "scikit-learn", "pandas", "numpy",
        "html", "css", "sass", "tailwind", "bootstrap",
        "agile", "scrum", "jira", "ci/cd", "jenkins", "terraform",
        "communication", "leadership", "team management", "project management",
    ]

    def parse(self, resume_text: str) -> dict:
        return {
            "name": self._extract_name(resume_text),
            "email": self._extract_email(resume_text),
            "phone": self._extract_phone(resume_text),
            "skills": self._extract_skills(resume_text.lower()),
            "experience_years": self._extract_experience_years(resume_text.lower()),
            "experience_roles": self._extract_roles(resume_text),
            "education": self._extract_education(resume_text),
            "projects": self._extract_projects(resume_text),
            "tools": self._extract_tools(resume_text.lower()),
        }

    def _extract_name(self, text: str) -> Optional[str]:
        lines = [l.strip() for l in text.split("\n") if l.strip()]
        for line in lines:
            if re.match(r'^[A-Z][\w.]*(\s+[A-Z][\w.]*){0,3}$', line) and len(line) < 60:
                return line
        if lines:
            return lines[0]
        return None

    def _extract_email(self, text: str) -> Optional[str]:
        match = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', text)
        return match.group(0) if match else None

    def _extract_phone(self, text: str) -> Optional[str]:
        match = re.search(r'\+?\d[\d\s\-().]{7,}\d', text)
        return match.group(0).strip() if match else None

    def _extract_skills(self, text: str) -> list:
        found = []
        text_lower = text.lower()
        for skill in self.SKILL_KEYWORDS:
            if skill in text_lower:
                found.append(skill)
        return found

    def _extract_experience_years(self, text: str) -> int:
        patterns = [
            r'(\d+)\+?\s*years?\s*(?:of)?\s*(?:experience|work|professional)',
            r'(?:experience|work|professional)\s*(?:of)?\s*(\d+)\+?\s*years?',
        ]
        for p in patterns:
            match = re.search(p, text)
            if match:
                return int(match.group(1))

        year_matches = re.findall(r'(?:19|20)\d{2}', text)
        if len(year_matches) >= 2:
            years = max(int(y) for y in year_matches) - min(int(y) for y in year_matches)
            return max(1, years)
        return 0

    def _extract_roles(self, text: str) -> list:
        roles = []
        lines = text.split("\n")
        for line in lines:
            line = line.strip()
            if re.match(r'^(?:-|\*|\d+[.)])\s*(.*)', line):
                line = re.sub(r'^(?:-|\*|\d+[.)])\s*', '', line)
            if any(kw in line.lower() for kw in ["engineer", "developer", "manager", "intern",
                                                  "lead", "architect", "analyst", "scientist"]):
                roles.append(line)
        return roles[:10]

    def _extract_education(self, text: str) -> list:
        entries = []
        edu_keywords = ["bachelor", "master", "phd", "ph.d", "b.s.", "m.s.", "b.e.", "m.e.",
                        "b.tech", "m.tech", "degree", "university", "college", "institute"]
        lines = text.split("\n")
        for line in lines:
            line_lower = line.lower()
            if any(kw in line_lower for kw in edu_keywords):
                cleaned = line.strip()
                if len(cleaned) < 120:
                    entries.append(cleaned)
        return entries[:5]

    def _extract_projects(self, text: str) -> list:
        projects = []
        lines = text.split("\n")
        in_project_section = False
        for line in lines:
            stripped = line.strip()
            if stripped.lower().startswith("project"):
                in_project_section = True
                continue
            if in_project_section:
                if stripped and not stripped.startswith(("skill", "education", "experience", "certif")):
                    projects.append(stripped)
                else:
                    in_project_section = False
        return projects[:5] if projects else []

    def _extract_tools(self, text: str) -> list:
        tool_keywords = [
            "docker", "kubernetes", "jenkins", "git", "github", "gitlab",
            "jira", "confluence", "slack", "vscode", "vim", "postman",
            "aws", "gcp", "azure", "terraform", "ansible", "grafana",
            "prometheus", "elasticsearch", "kibana", "tableau", "power bi",
            "excel", "photoshop", "figma", "sketch", "jupyter",
        ]
        return [t for t in tool_keywords if t in text]
