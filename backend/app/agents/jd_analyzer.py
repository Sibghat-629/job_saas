import re


class JDAnalyzer:
    """Extract structured requirements from a job description."""

    REQUIRED_SKILL_SIGNALS = [
        "must have", "required", "requirement", "need", "essential",
        "minimum", "proficient", "expert in", "strong knowledge",
    ]
    PREFERRED_SKILL_SIGNALS = [
        "preferred", "nice to have", "plus", "bonus", "good to have",
        "desired", "advantage", "ideal candidate",
    ]

    SKILL_KEYWORDS = [
        "python", "javascript", "typescript", "java", "c++", "go", "rust",
        "react", "angular", "vue", "node", "django", "flask", "fastapi",
        "sql", "postgresql", "mysql", "mongodb", "redis", "docker", "kubernetes",
        "aws", "gcp", "azure", "git", "linux", "rest", "graphql",
        "machine learning", "deep learning", "nlp", "tensorflow", "pytorch",
        "html", "css", "tailwind", "bootstrap", "ci/cd", "terraform",
        "agile", "scrum", "communication", "leadership",
    ]

    SENIORITY_KEYWORDS = {
        "intern": "internship",
        "junior": "junior",
        "entry": "junior",
        "mid": "mid-level",
        "intermediate": "mid-level",
        "senior": "senior",
        "lead": "senior",
        "principal": "senior",
        "staff": "senior",
        "manager": "senior",
    }

    def analyze(self, description: str) -> dict:
        text_lower = description.lower()
        required = self._extract_skills_by_signal(text_lower, self.REQUIRED_SKILL_SIGNALS)
        preferred = self._extract_skills_by_signal(text_lower, self.PREFERRED_SKILL_SIGNALS)

        if not required and not preferred:
            required = self._find_all_skills(text_lower)

        return {
            "required_skills": list(set(required)),
            "preferred_skills": list(set(preferred)),
            "seniority_level": self._detect_seniority(text_lower),
            "responsibilities": self._extract_responsibilities(description),
        }

    def _extract_skills_by_signal(self, text: str, signals: list) -> list:
        found = []
        lines = text.split("\n")
        capture_next = False
        for line in lines:
            line_lower = line.lower().strip()
            if capture_next:
                for skill in self.SKILL_KEYWORDS:
                    if skill in line_lower and skill not in found:
                        found.append(skill)
                if not line_lower or not line_lower.startswith(("-", "*", "•")):
                    capture_next = False
            if any(signal in line_lower for signal in signals):
                capture_next = True
                for skill in self.SKILL_KEYWORDS:
                    if skill in line_lower and skill not in found:
                        found.append(skill)
        return found

    def _find_all_skills(self, text: str) -> list:
        return [s for s in self.SKILL_KEYWORDS if s in text]

    def _detect_seniority(self, text: str) -> str:
        levels_found = []
        for word, level in self.SENIORITY_KEYWORDS.items():
            if word in text:
                levels_found.append(level)
        if not levels_found:
            return "mid-level"
        if "senior" in levels_found:
            return "senior"
        if "junior" in levels_found:
            return "junior"
        return levels_found[0]

    def _extract_responsibilities(self, text: str) -> list:
        responsibilities = []
        lines = text.split("\n")
        capture = False
        for line in lines:
            stripped = line.strip()
            if re.match(r'^responsibilities?|what you\'ll do|key duties|role & responsibilities', stripped, re.I):
                capture = True
                continue
            if capture:
                if stripped and not stripped.startswith(("required", "qualifications", "skill", "about")):
                    responsibilities.append(stripped)
                else:
                    break
        return responsibilities[:10]
