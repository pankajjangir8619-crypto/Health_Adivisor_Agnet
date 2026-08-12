# HealthAdvisor AI

AI-powered Health Advisory Agent using Flask, RAG, multi-agent orchestration, and IBM Granite/watsonx.ai integration points.

## Features
- Health Advisory Chat
- Personalized health profile
- Health-risk analysis
- Disease-specific guidance
- Preventive health suggestions
- Food feedback
- RAG knowledge retrieval
- SQLite meal logging
- Personalized health plan
- Dashboard
- IBM Granite/watsonx.ai adapter
- Demo mode without API credentials

## Run
```bash
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python app.py
```

Open http://127.0.0.1:5000

## Architecture
User -> Orchestrator -> Nutrition Knowledge Agent / Health Risk Agent / Disease Advisory Agent / Preventive Health Agent / Food Feedback Agent -> RAG + Granite -> Personalized Advisory

## Safety
This is a student/demo project for general health and nutrition information. It is not a medical diagnosis or treatment system.
