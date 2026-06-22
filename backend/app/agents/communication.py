class CommunicationEngine:
    """Generate HR communication emails."""

    COMPANY_NAME = "TechCorp"
    HIRING_TEAM = "Talent Acquisition Team"

    def generate(self, decision: str, candidate: dict, job: dict) -> str:
        if decision == "SHORTLIST":
            return self._shortlist_email(candidate, job)
        elif decision == "REVIEW":
            return self._review_email(candidate, job)
        elif decision == "REJECT":
            return self._rejection_email(candidate, job)
        return ""

    def _shortlist_email(self, candidate: dict, job: dict) -> str:
        name = candidate.get("name", "Candidate")
        title = job.get("title", "the position")
        company = job.get("company", self.COMPANY_NAME)
        return (
            f"Subject: Interview Invitation for {title} at {company}\n\n"
            f"Dear {name},\n\n"
            f"Congratulations! We were impressed by your profile and experience. "
            f"After reviewing your application for the {title} position at {company}, "
            f"we would like to invite you for an interview.\n\n"
            f"During the interview, we will discuss your technical background, "
            f"past projects, and how your skills align with our team's goals.\n\n"
            f"Please reply to this email with your availability for next week, "
            f"and we will schedule a call.\n\n"
            f"We look forward to speaking with you!\n\n"
            f"Best regards,\n"
            f"{self.HIRING_TEAM}\n"
            f"{company}"
        )

    def _review_email(self, candidate: dict, job: dict) -> str:
        name = candidate.get("name", "Candidate")
        title = job.get("title", "the position")
        company = job.get("company", self.COMPANY_NAME)
        return (
            f"Subject: Application Update - {title} at {company}\n\n"
            f"Dear {name},\n\n"
            f"Thank you for applying to the {title} position at {company}. "
            f"Your application is currently under review by our hiring team.\n\n"
            f"We have noted several strengths in your profile and are evaluating "
            f"how your experience aligns with the role requirements.\n\n"
            f"We will follow up with you within the next 5-7 business days with "
            f"an update on your application status.\n\n"
            f"If you have any questions in the meantime, feel free to reach out.\n\n"
            f"Best regards,\n"
            f"{self.HIRING_TEAM}\n"
            f"{company}"
        )

    def _rejection_email(self, candidate: dict, job: dict) -> str:
        name = candidate.get("name", "Candidate")
        title = job.get("title", "the position")
        company = job.get("company", self.COMPANY_NAME)
        return (
            f"Subject: Update on your application for {title} at {company}\n\n"
            f"Dear {name},\n\n"
            f"Thank you for taking the time to apply for the {title} position at "
            f"{company}. We appreciate your interest in joining our team.\n\n"
            f"After careful review, we have decided to move forward with other "
            f"candidates whose qualifications more closely match the role requirements.\n\n"
            f"We encourage you to apply for future openings that match your profile. "
            f"We wish you the best in your job search.\n\n"
            f"Best regards,\n"
            f"{self.HIRING_TEAM}\n"
            f"{company}"
        )
