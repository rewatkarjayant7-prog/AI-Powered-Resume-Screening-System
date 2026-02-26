import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.database import Base
from app.models.job import JobDescription

# Ensure we're using the correct database path locally
DATABASE_URL = "sqlite:///./resume.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def seed_jobs():
    db = SessionLocal()
    
    # Check if there are already some jobs, so we don't accidentally duplicate
    existing_jobs = db.query(JobDescription).count()
    if existing_jobs >= 20:
        print(f"Database already has {existing_jobs} jobs. Skipping seed.")
        db.close()
        return

    jobs_data = [
        {
            "title": "Frontend React Developer",
            "experience_required": "2+ Years",
            "skills_required": "React, JavaScript, Tailwind, Redux",
            "description": "Looking for a proactive Frontend Developer to build clean user interfaces. Must have solid React experience and an eye for design."
        },
        {
            "title": "Backend Python Engineer",
            "experience_required": "4+ Years",
            "skills_required": "Python, FastAPI, PostgreSQL, Docker",
            "description": "We need an experienced Python developer to build highly concurrent REST APIs using FastAPI and SQLAlchemy."
        },
        {
            "title": "Machine Learning Engineer",
            "experience_required": "3+ Years",
            "skills_required": "Python, TensorFlow, PyTorch, scikit-learn",
            "description": "Join our AI team to build and train predictive models. Experience with NLP (spaCy / transformers) is highly preferred."
        },
        {
            "title": "Data Scientist",
            "experience_required": "1-3 Years",
            "skills_required": "SQL, Python, Pandas, Tableau",
            "description": "Seeking a data enthusiast to analyze user metrics, build dashboards, and provide actionable business insights."
        },
        {
            "title": "DevOps Engineer",
            "experience_required": "5+ Years",
            "skills_required": "AWS, Kubernetes, CI/CD, Terraform",
            "description": "Responsible for managing and scaling our cloud infrastructure. Must be proficient in Infrastructure as Code and deployment pipelines."
        },
        {
            "title": "Full Stack Software Engineer",
            "experience_required": "3+ Years",
            "skills_required": "Node.js, React, Express, MongoDB",
            "description": "Looking for a versatile MERN stack developer to handle both our frontend applications and backend API logic."
        },
        {
            "title": "UI/UX Designer",
            "experience_required": "2+ Years",
            "skills_required": "Figma, Adobe XD, Wireframing",
            "description": "We need a creative designer to mock up application workflows, create high-fidelity prototypes, and design graphic assets."
        },
        {
            "title": "Quality Assurance (QA) Tester",
            "experience_required": "1+ Year",
            "skills_required": "Selenium, Cypress, Manual Testing",
            "description": "Ensure the quality of our releases. You will be writing automated test scripts and performing exploratory manual testing."
        },
        {
            "title": "Product Manager",
            "experience_required": "5+ Years",
            "skills_required": "Agile, Jira, Product Strategy",
            "description": "Lead cross-functional teams to deliver impactful products. Ideal candidate has a technical background and strong leadership skills."
        },
        {
            "title": "iOS Developer",
            "experience_required": "3+ Years",
            "skills_required": "Swift, Xcode, CoreData",
            "description": "Build our flagship mobile application for iPhone and iPad. Deep knowledge of Apple's UI guidelines is required."
        },
        {
            "title": "Android Developer",
            "experience_required": "3+ Years",
            "skills_required": "Kotlin, Android Studio, Jetpack Compose",
            "description": "Develop and maintain our Android application. Experience working with background services and local databases is a must."
        },
        {
            "title": "Cybersecurity Analyst",
            "experience_required": "4+ Years",
            "skills_required": "Network Security, Penetration Testing, SIEM",
            "description": "Protect our infrastructure from vulnerabilities. You will run audits, manage firewalls, and respond to security incidents."
        },
        {
            "title": "Database Administrator (DBA)",
            "experience_required": "5+ Years",
            "skills_required": "PostgreSQL, MySQL, Performance Tuning",
            "description": "Manage our highly available database clusters. Need someone strong in query optimization and backup strategies."
        },
        {
            "title": "Cloud Architect",
            "experience_required": "7+ Years",
            "skills_required": "GCP/AWS, System Design, Microservices",
            "description": "Design the technical roadmap for our transition to microservices. Certifications in cloud computing are highly desired."
        },
        {
            "title": "Blockchain Developer",
            "experience_required": "2+ Years",
            "skills_required": "Solidity, Ethereum, Web3.js",
            "description": "Help us build decentralized applications (dApps) and smart contracts. Strong cryptographic knowledge required."
        },
        {
            "title": "Technical Writer",
            "experience_required": "1-3 Years",
            "skills_required": "Documentation, Markdown, API Design",
            "description": "Translate complex technical concepts into readable documentation for our users and API developers."
        },
        {
            "title": "Salesforce Developer",
            "experience_required": "3+ Years",
            "skills_required": "Apex, Lightning Web Components, SOQL",
            "description": "Customize and maintain our Salesforce CRM instance. Must be capable of building complex triggers and integrations."
        },
        {
            "title": "Java Spring Boot Developer",
            "experience_required": "4+ Years",
            "skills_required": "Java, Spring Boot, Hibernate",
            "description": "Build enterprise-grade backend services using the Spring framework. Looking for someone obsessed with clean code and design patterns."
        },
        {
            "title": "Site Reliability Engineer (SRE)",
            "experience_required": "4+ Years",
            "skills_required": "Linux, Python/Go, Prometheus, Grafana",
            "description": "Keep our systems fast and reliable. You'll build observability tooling and automate away manual operational pain."
        },
        {
            "title": "Data Engineer",
            "experience_required": "3+ Years",
            "skills_required": "Spark, Kafka, Airflow, SQL",
            "description": "Construct robust ETL pipelines, process streaming data events, and manage our data lake architecture."
        }
    ]

    for jd in jobs_data:
        new_job = JobDescription(
            title=jd["title"],
            experience_required=jd["experience_required"],
            skills_required=jd["skills_required"],
            description=jd["description"]
        )
        db.add(new_job)

    db.commit()
    print("Successfully seeded 20 different job descriptions to the database!")
    db.close()

if __name__ == "__main__":
    seed_jobs()
