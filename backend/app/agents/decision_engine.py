class DecisionEngine:
    """Make hiring decisions based on candidate score."""

    def decide(self, match_result: dict, candidate: dict, job: dict) -> dict:
        score = match_result.get("score", 0)
        skill_match = match_result.get("skill_match", 0)
        experience_match = match_result.get("experience_match", 0)

        if score >= 90:
            decision = "SHORTLIST"
            reasoning = self._reasoning_shortlist(score, skill_match, experience_match, candidate, job)
        elif score >= 75:
            decision = "SHORTLIST"
            reasoning = self._reasoning_strong_match(score, skill_match, experience_match, candidate, job)
        elif score >= 60:
            decision = "REVIEW"
            reasoning = self._reasoning_review(score, skill_match, experience_match, candidate, job)
        else:
            decision = "REJECT"
            reasoning = self._reasoning_reject(score, skill_match, experience_match, candidate, job)

        return {"decision": decision, "reasoning": reasoning}

    def _reasoning_shortlist(self, score, skill_match, experience_match, candidate, job) -> str:
        return (
            f"Exceptional match (score: {score}/100). "
            f"Skill alignment at {skill_match}% with strong experience relevance ({experience_match}%). "
            f"Candidate's profile closely matches the requirements for {job.get('title', 'the role')}. "
            f"Proceed to interview stage."
        )

    def _reasoning_strong_match(self, score, skill_match, experience_match, candidate, job) -> str:
        return (
            f"Strong match (score: {score}/100). "
            f"Skill alignment at {skill_match}% and experience relevance at {experience_match}%. "
            f"Candidate is a solid fit for {job.get('title', 'the role')} with minor gaps. "
            f"Recommended for shortlist."
        )

    def _reasoning_review(self, score, skill_match, experience_match, candidate, job) -> str:
        gaps = []
        if skill_match < 60:
            gaps.append("skill gaps")
        if experience_match < 50:
            gaps.append("limited experience")
        gap_text = " and ".join(gaps) if gaps else "mixed profile"
        return (
            f"Moderate match (score: {score}/100). "
            f"Skill alignment at {skill_match}%, experience relevance at {experience_match}%. "
            f"Notable {gap_text} for {job.get('title', 'the role')}. "
            f"Needs manual HR review before proceeding."
        )

    def _reasoning_reject(self, score, skill_match, experience_match, candidate, job) -> str:
        primary_reason = "insufficient skill alignment" if skill_match < 40 else "limited relevant experience"
        return (
            f"Weak match (score: {score}/100). "
            f"Skill alignment at {skill_match}% with experience relevance at {experience_match}%. "
            f"Decision based on {primary_reason} for {job.get('title', 'the role')}. "
            f"Not recommended for further processing."
        )
