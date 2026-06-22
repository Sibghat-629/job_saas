"""Seed the database with sample jobs and candidates for testing."""

from app.database import SessionLocal, engine, Base
from app.models.job import Job
from app.models.candidate import Candidate
from app.agents.jd_analyzer import JDAnalyzer
from app.agents.resume_parser import ResumeParser

Base.metadata.create_all(bind=engine)

jd_analyzer = JDAnalyzer()
resume_parser = ResumeParser()
db = SessionLocal()

try:
    if db.query(Job).count() > 0:
        print("Database already has data. Skipping seed.")
    else:
        # === JOB 1: Senior Python Backend Engineer ===
        jd1 = """We are looking for a Senior Python Backend Engineer to join our team.

Responsibilities:
- Design and build scalable REST APIs using FastAPI and Django
- Work with PostgreSQL and Redis for data storage and caching
- Deploy and manage services on AWS using Docker and Kubernetes
- Write unit tests and integration tests
- Participate in code reviews and mentor junior developers

Required Skills:
- 5+ years of experience in Python backend development
- Strong knowledge of FastAPI, Django, or Flask
- Experience with PostgreSQL and Redis
- Familiarity with Docker and Kubernetes
- Experience with AWS cloud services
- Strong problem-solving and communication skills

Preferred Skills:
- Experience with GraphQL
- Knowledge of CI/CD pipelines
- Experience with event-driven architectures
- Familiarity with Terraform
"""

        analysis1 = jd_analyzer.analyze(jd1)
        job1 = Job(
            title="Senior Python Backend Engineer",
            company="TechCorp",
            description=jd1,
            required_skills=analysis1["required_skills"],
            preferred_skills=analysis1["preferred_skills"],
            seniority_level=analysis1["seniority_level"],
            responsibilities=analysis1["responsibilities"],
        )
        db.add(job1)

        # === JOB 2: Frontend React Developer ===
        jd2 = """We are hiring a Frontend React Developer to build modern web applications.

Responsibilities:
- Build reusable UI components with React and TypeScript
- Implement responsive designs with Tailwind CSS
- Integrate REST APIs and GraphQL endpoints
- Write unit and integration tests
- Collaborate with designers and backend engineers

Required Skills:
- 3+ years of experience with React
- Strong knowledge of TypeScript
- Experience with Tailwind CSS or similar frameworks
- Understanding of REST APIs
- Experience with version control (Git)

Preferred Skills:
- Experience with Next.js
- Knowledge of state management (Redux, Zustand)
- Familiarity with testing frameworks (Jest, React Testing Library)
- Experience with GraphQL
"""

        analysis2 = jd_analyzer.analyze(jd2)
        job2 = Job(
            title="Frontend React Developer",
            company="TechCorp",
            description=jd2,
            required_skills=analysis2["required_skills"],
            preferred_skills=analysis2["preferred_skills"],
            seniority_level=analysis2["seniority_level"],
            responsibilities=analysis2["responsibilities"],
        )
        db.add(job2)

        # === JOB 3: Machine Learning Engineer ===
        jd3 = """We are seeking a Machine Learning Engineer to build and deploy ML models.

Responsibilities:
- Design and implement machine learning pipelines
- Train and deploy NLP and computer vision models
- Work with large datasets using SQL and Python
- Optimize model performance and scalability
- Collaborate with product and engineering teams

Required Skills:
- 3+ years of experience in machine learning
- Proficiency in Python and ML frameworks (TensorFlow, PyTorch)
- Experience with NLP techniques and tools
- Strong SQL skills for data analysis
- Experience deploying ML models to production

Preferred Skills:
- Experience with MLOps tools
- Knowledge of deep learning architectures
- Experience with cloud ML platforms (AWS SageMaker, GCP AI)
- Published research papers or open-source contributions
"""

        analysis3 = jd_analyzer.analyze(jd3)
        job3 = Job(
            title="Machine Learning Engineer",
            company="TechCorp",
            description=jd3,
            required_skills=analysis3["required_skills"],
            preferred_skills=analysis3["preferred_skills"],
            seniority_level=analysis3["seniority_level"],
            responsibilities=analysis3["responsibilities"],
        )
        db.add(job3)

        db.commit()

        # === CANDIDATE 1: Strong Backend Engineer ===
        resume1 = """Alex Johnson
alex.johnson@email.com | +1-555-0123

Senior Backend Engineer with 6 years of experience building scalable systems.

EXPERIENCE
Senior Backend Engineer - DataFlow Inc (2021-Present)
- Built REST APIs using FastAPI and Django serving 10M+ requests/day
- Designed PostgreSQL database schemas and optimized queries
- Managed Docker containers and Kubernetes clusters on AWS
- Implemented Redis caching layer reducing response times by 60%

Backend Developer - CloudSync (2019-2021)
- Developed microservices with Python and Flask
- Worked with MySQL and implemented CI/CD pipelines
- Built monitoring dashboards with Grafana and Prometheus

SKILLS
Python, FastAPI, Django, PostgreSQL, Redis, Docker, Kubernetes, AWS,
Git, REST APIs, CI/CD, Terraform, Linux, GraphQL

EDUCATION
B.S. Computer Science - MIT (2015-2019)

PROJECTS
- OrderFlow: High-throughput order processing system using event-driven architecture
- CacheWise: Distributed caching solution built on Redis Cluster
"""

        parsed1 = resume_parser.parse(resume1)
        cand1 = Candidate(
            name=parsed1["name"],
            email=parsed1["email"],
            resume_text=resume1,
            skills=parsed1["skills"],
            experience_years=parsed1["experience_years"],
            experience_roles=parsed1["experience_roles"],
            education=parsed1["education"],
            projects=parsed1["projects"],
            tools=parsed1["tools"],
        )
        db.add(cand1)

        # === CANDIDATE 2: Mid-level Frontend Developer ===
        resume2 = """Sarah Chen
sarah.chen@email.com | +1-555-0456

Frontend Developer with 4 years of experience in React and TypeScript.

EXPERIENCE
Frontend Developer - WebStudio (2020-Present)
- Built React applications with TypeScript and Tailwind CSS
- Integrated REST APIs and implemented state management with Redux
- Developed responsive designs and improved Lighthouse scores by 40%
- Mentored 2 junior developers

Junior Frontend Developer - StartApp (2018-2020)
- Created UI components with React and CSS modules
- Worked with Git in an Agile team environment
- Wrote unit tests using Jest and React Testing Library

SKILLS
React, TypeScript, JavaScript, HTML, CSS, Tailwind CSS, Redux,
Git, REST APIs, Jest, Responsive Design, Agile

EDUCATION
B.A. Computer Science - UC Berkeley (2014-2018)

PROJECTS
- Portfolio Builder: Drag-and-drop portfolio website builder
- EcomUI: Reusable e-commerce component library
"""

        parsed2 = resume_parser.parse(resume2)
        cand2 = Candidate(
            name=parsed2["name"],
            email=parsed2["email"],
            resume_text=resume2,
            skills=parsed2["skills"],
            experience_years=parsed2["experience_years"],
            experience_roles=parsed2["experience_roles"],
            education=parsed2["education"],
            projects=parsed2["projects"],
            tools=parsed2["tools"],
        )
        db.add(cand2)

        # === CANDIDATE 3: Machine Learning Engineer ===
        resume3 = """Dr. Michael Park
michael.park@email.com | +1-555-0789

ML Engineer with 5 years of experience in NLP and deep learning.

EXPERIENCE
ML Engineer - AI Labs (2021-Present)
- Built NLP pipelines for text classification and named entity recognition
- Deployed TensorFlow models to production using AWS SageMaker
- Processed large datasets using SQL and Python pandas
- Reduced model inference latency by 70% through optimization

Data Scientist - DataWise (2019-2021)
- Developed machine learning models for predictive analytics
- Worked with PyTorch for deep learning research projects
- Created data visualization dashboards with Tableau

SKILLS
Python, TensorFlow, PyTorch, NLP, SQL, pandas, NumPy, scikit-learn,
Docker, AWS SageMaker, Git, Machine Learning, Deep Learning

EDUCATION
Ph.D. Computer Science (ML focus) - Stanford (2015-2019)
M.S. Computer Science - Stanford (2013-2015)

PROJECTS
- TextClassify: Production NLP classification system achieving 94% accuracy
- VisionAI: Computer vision pipeline for automated quality inspection
"""

        parsed3 = resume_parser.parse(resume3)
        cand3 = Candidate(
            name=parsed3["name"],
            email=parsed3["email"],
            resume_text=resume3,
            skills=parsed3["skills"],
            experience_years=parsed3["experience_years"],
            experience_roles=parsed3["experience_roles"],
            education=parsed3["education"],
            projects=parsed3["projects"],
            tools=parsed3["tools"],
        )
        db.add(cand3)

        # === CANDIDATE 4: Weak match for all (junior, different stack) ===
        resume4 = """Emily Davis
emily.davis@email.com | +1-555-0111

Junior Developer with 1 year of experience.

EXPERIENCE
Junior Developer - SmallBiz (2023-Present)
- Built simple websites using WordPress and PHP
- Basic HTML and CSS modifications
- Managed email campaigns using Mailchimp

SKILLS
HTML, CSS, PHP, WordPress, Mailchimp, Basic JavaScript, Excel

EDUCATION
B.A. Communications - State University (2018-2022)

PROJECTS
- SmallBiz Website: Company website redesign using WordPress
"""

        parsed4 = resume_parser.parse(resume4)
        cand4 = Candidate(
            name=parsed4["name"],
            email=parsed4["email"],
            resume_text=resume4,
            skills=parsed4["skills"],
            experience_years=parsed4["experience_years"],
            experience_roles=parsed4["experience_roles"],
            education=parsed4["education"],
            projects=parsed4["projects"],
            tools=parsed4["tools"],
        )
        db.add(cand4)

        # === CANDIDATE 5: Strong full-stack, relevant to multiple jobs ===
        resume5 = """David Kim
david.kim@email.com | +1-555-0222

Full-Stack Engineer with 7 years of experience.

EXPERIENCE
Senior Full-Stack Engineer - ScaleUp Inc (2020-Present)
- Built full-stack applications with React, TypeScript, and Django
- Designed and implemented REST APIs and GraphQL endpoints
- Managed AWS infrastructure including EC2, RDS, and Lambda
- Led migration from monolithic to microservices architecture

Full-Stack Developer - GrowthCorp (2017-2020)
- Developed features using React, Node.js, and PostgreSQL
- Wrote comprehensive test suites with Jest and pytest
- Participated in Agile ceremonies and sprint planning

SKILLS
Python, JavaScript, TypeScript, React, Django, Node.js, PostgreSQL,
Redis, Docker, Kubernetes, AWS, Git, REST APIs, GraphQL, CI/CD,
Terraform, Agile

EDUCATION
B.S. Computer Engineering - Georgia Tech (2013-2017)

PROJECTS
- MicroFrontend: Enterprise micro-frontend architecture framework
- API Gateway: Custom API gateway with rate limiting and caching
"""

        parsed5 = resume_parser.parse(resume5)
        cand5 = Candidate(
            name=parsed5["name"],
            email=parsed5["email"],
            resume_text=resume5,
            skills=parsed5["skills"],
            experience_years=parsed5["experience_years"],
            experience_roles=parsed5["experience_roles"],
            education=parsed5["education"],
            projects=parsed5["projects"],
            tools=parsed5["tools"],
        )
        db.add(cand5)

        db.commit()
        print("Seed data created successfully!")
        print(f"  Jobs: 3 (Senior Python Backend, Frontend React Developer, ML Engineer)")
        print(f"  Candidates: 5 (Alex, Sarah, Michael, Emily, David)")

finally:
    db.close()
