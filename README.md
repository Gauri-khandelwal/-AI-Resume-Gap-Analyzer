# AI Resume-to-Job Description Gap Analyzer

An AI-powered application that analyzes resumes against job descriptions, identifies missing skills, provides personalized learning recommendations, and generates AI-powered resume improvement suggestions.

Built using Python, NLP, Retrieval-Augmented Generation (RAG), FAISS, Ollama, and Streamlit.

## Project Overview

Finding the right skills for a job can be challenging for students and job seekers.

This project helps candidates understand how well their resumes match a particular job description. It extracts technical skills from uploaded resumes and job descriptions, compares them, identifies skill gaps, and provides recommendations to improve employability.

## Key Features

### 1. Resume-to-Job Description Skill Matching
- Upload a resume in PDF format.
- Enter a job description.
- Extract skills from both documents.
- Identify matched and missing skills.
- Calculate an overall skill match percentage.

### 2. RAG-Powered AI Resume Insights
- Uses Retrieval-Augmented Generation.
- Extracts and processes resume content.
- Retrieves relevant information using FAISS.
- Generates context-based answers using Ollama and Qwen3.

### 3. AI Resume Bullet Improvement
- Improves resume bullet points.
- Suggests professional wording.
- Uses AI-assisted text improvement.

### 4. Personalized Skill Learning Recommendations
- Identifies missing technical skills.
- Suggests learning topics and resources.
- Recommends practical project ideas.

### 5. ATS Resume Readiness Checker
- Checks important resume sections.
- Identifies missing information.
- Provides suggestions to improve resume readiness.

### 6. AI Resume Builder
- Collects personal and academic information.
- Organizes technical skills, experience, and projects.
- Generates a professional resume summary.
- Provides a downloadable PDF resume.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Machine Learning | Scikit-learn |
| NLP | Natural Language Processing |
| Embeddings | Sentence Transformers |
| Vector Search | FAISS |
| Generative AI | Ollama, Qwen3 |
| PDF Processing | PyMuPDF |
| PDF Generation | ReportLab |
| Development Tools | VS Code, Jupyter Notebook, Git, GitHub |

## Project Structure

```text
AI-Resume-Gap-Analyzer/
│
## 📸 Project Screenshots

### Home Page
![Home Page](screenshots/home.png)

### Skill Matching
![Skill Matching](screenshots/skill_matching.png)

### RAG AI Insights
![RAG Insights](screenshots/rag_insights.png)