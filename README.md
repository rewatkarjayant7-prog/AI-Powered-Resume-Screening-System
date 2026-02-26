# AI-Powered Resume Screening & Candidate Ranking System 🚀

An end-to-end full-stack web application designed to automatically screen resumes (PDF/DOCX), match them with job descriptions, and score/rank candidates using AI and NLP techniques.

## Features ✨

- **🚀 FastAPI Backend**: High performance, async Python backend.
- **⚛️ React + Tailwind CSS**: Premium, responsive, and beautiful UI.
- **🧠 NLP Engine**: Uses `spaCy` for text preprocessing, tokenization, and lemmatization. TF-IDF and Cosine Similarity to calculate candidate fit.
- **📄 Resume Parsing**: Handles both PDF (PyMuPDF) and DOCX files.
- **🔐 Secure Auth**: JWT-based authentication and role checking.
- **🐳 Docker Ready**: Effortless deployment with docker-compose.

---

## 🏗️ Architecture Stack

- **Frontend**: React.js, Vite, TailwindCSS v4, Axios, React Router.
- **Backend**: Python 3.10+, FastAPI, SQLAlchemy, scikit-learn, spaCy.
- **Database**: PostgreSQL.

---

## 🏃 Getting Started (Local Development)

### Prerequisites
- Python 3.10+
- Node.js 18+
- PostgreSQL
- Local or Docker environment

### 1️⃣ Database Setup
Create a PostgreSQL database named `resume_db` locally, or skip this if using the Docker setup.

### 2️⃣ Backend Setup
```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate

pip install -r requirements.txt
python -m spacy download en_core_web_sm

# Start the server (Will auto-create DB tables)
uvicorn app.main:app --reload
```

### 3️⃣ Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

The application will be available at:
- **Frontend UI**: http://localhost:5173
- **Backend API & Swagger Docs**: http://localhost:8000/docs

---

## 🐳 Docker Deployment

To run the entire stack (Postgres Database, FastAPI Backend, React Frontend) via Docker:

```bash
docker-compose up --build -d
```
Your backend will run on port `8000` and the frontend on port `5173`. Wait for the database to spin up fully before the backend API becomes available.

---

## 🎓 Viva / Interview Summary

If you are asked to explain this project in an interview or academic viva, here are the core concepts used:
1. **How it works:** Recruiter creates a Job Description. A candidate's resume is uploaded. The text is extracted via file parsers.
2. **Preprocessing:** We use **spaCy** to clean the text (lowercase, remove stopwords, punctuations, and lemmatize).
3. **Vectorization:** We convert both the Resume Text and JD Text into numerical vectors using **TF-IDF (Term Frequency - Inverse Document Frequency)**.
4. **Scoring Model:** We calculate the **Cosine Similarity** between the JD vector and the Resume vector. The closer the vectors are, the higher the score (closer to 1.0 or 100%).
5. **Security:** REST APIs are protected using OAuth2 JWT Tokens. Passwords are mathematically hashed using Bcrypt.
