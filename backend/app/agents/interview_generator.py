class InterviewGenerator:
    """Generate contextual interview questions based on resume and job."""

    TECHNICAL_TOPICS = {
        "python": ["Explain Python decorators and give an example.", "How does Python's GIL affect multithreading?", "What is the difference between __str__ and __repr__?"],
        "javascript": ["Explain closures in JavaScript.", "How does the event loop work?", "What's the difference between var, let, and const?"],
        "react": ["Explain the virtual DOM and how React uses it.", "What are hooks? Give an example of useEffect.", "How does React handle state management?"],
        "typescript": ["What are TypeScript generics and when would you use them?", "Explain the difference between interface and type."],
        "django": ["Explain Django ORM and how it handles migrations.", "What is middleware in Django?"],
        "flask": ["How does Flask handle routing and request contexts?", "Explain Flask blueprints."],
        "fastapi": ["How does FastAPI handle dependency injection?", "Explain Pydantic models in FastAPI."],
        "docker": ["Explain the difference between a container and an image.", "How do you manage multi-container applications?"],
        "kubernetes": ["What are Kubernetes pods and how do they work?", "Explain Kubernetes deployments vs statefulsets."],
        "aws": ["Explain S3 storage classes.", "How does AWS Lambda work?"],
        "sql": ["Explain JOIN types in SQL.", "What is indexing and how does it improve query performance?"],
        "mongodb": ["Explain MongoDB aggregation pipeline.", "How does MongoDB handle indexing?"],
        "machine learning": ["Explain overfitting and how to prevent it.", "What is the bias-variance tradeoff?"],
        "nlp": ["Explain how transformers work.", "What is the difference between word2vec and GloVe?"],
    }

    BEHAVIORAL_QUESTIONS = [
        "Tell me about a time you had to debug a complex issue in production. What was your approach?",
        "Describe a project where you had to collaborate across teams. How did you handle communication?",
        "Tell me about a time you had to learn a new technology quickly to meet a deadline.",
        "Describe a situation where you disagreed with a technical decision. How did you handle it?",
        "What's the most technically challenging bug you've ever fixed and how did you solve it?",
    ]

    def generate(self, candidate: dict, job: dict) -> list:
        questions = []
        skills = [s.lower() for s in candidate.get("skills", [])]
        projects = candidate.get("projects", [])
        used_topics = set()

        tech_questions = self._generate_technical(skills, projects, job, used_topics)
        questions.extend(tech_questions)

        if len(questions) < 3:
            fallback = self._fallback_technical(job)
            questions.extend(fallback)

        behavioral = self._generate_behavioral(candidate, job)
        questions.extend(behavioral)

        return questions[:8]

    def _generate_technical(self, skills: list, projects: list, job: dict, used_topics: set) -> list:
        questions = []
        job_skills = set(job.get("required_skills", []) + job.get("preferred_skills", []))
        relevant_skills = [s for s in skills if s in job_skills]

        for skill in relevant_skills:
            if skill in self.TECHNICAL_TOPICS and skill not in used_topics:
                pool = self.TECHNICAL_TOPICS[skill]
                for q in pool:
                    if len(questions) < 4:
                        questions.append(self._contextualize(q, skill, projects))
                        used_topics.add(skill)
        return questions[:4]

    def _contextualize(self, question: str, skill: str, projects: list) -> str:
        if projects:
            relevant = [p for p in projects if skill in p.lower()]
            if relevant:
                return f"Based on your experience with {relevant[0][:60]}... {question}"
        return question

    def _fallback_technical(self, job: dict) -> list:
        title = job.get("title", "").lower()
        if "frontend" in title or "react" in title:
            return [
                "How do you optimize rendering performance in a React application?",
                "Explain how you would architect a scalable frontend application.",
            ]
        if "backend" in title or "api" in title:
            return [
                "How would you design a scalable REST API?",
                "Explain how you handle database migrations in production.",
            ]
        if "full stack" in title or "fullstack" in title:
            return [
                "How do you approach designing both frontend and backend for a new feature?",
                "Explain your experience with end-to-end testing.",
            ]
        if "data" in title or "ml" in title or "machine learning" in title:
            return [
                "How do you handle imbalanced datasets in machine learning?",
                "Explain how you would deploy and monitor an ML model in production.",
            ]
        return [
            "Walk me through your approach to solving a complex technical problem.",
            "How do you stay current with new technologies and tools?",
        ]

    def _generate_behavioral(self, candidate: dict, job: dict) -> list:
        import random
        selected = random.sample(self.BEHAVIORAL_QUESTIONS,
                                 min(2, len(self.BEHAVIORAL_QUESTIONS)))

        projects = candidate.get("projects", [])
        if projects:
            selected[0] = f"In your project '{projects[0][:50]}...', {selected[0].lower()}"
        return selected[:2]
