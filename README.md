# AI Resume Screening Agent 

An AI-powered Resume Analyzer that evaluates resumes against job descriptions and provides ATS-style insights using Google Gemini.



# Overview

This project allows users to upload a resume (PDF) and compare it with a job description. The system analyzes the resume and returns structured insights like skills, missing skills, strengths, weaknesses, ATS score, and suggestions.



# Features

- Upload PDF Resume
- AI Analysis using Gemini
- Extract skills from resume
- Compare with Job Description
- Identify missing skills
- Show strengths & weaknesses
- ATS Score (0–100)
- Improvement suggestions



# Tech Stack

- Python
- Streamlit
- LangChain
- Google Generative AI 
- pdfplumber
- Pydantic
- dotenv



# Project Structure
AI_RESUME_ANALYZER/
│
├── project.py
├── .env 
├── requirements.txt 
└── README.md 

# Installation

1. Clone Repository
git clone https://github.com/shamalashivani/AI-Resume-Analyzer.git
cd ai-resume-analyzer

2. Create Virtual Environment
python -m venv virtual-env
virtal-env\Scripts\activate


3. Install Dependencies
pip install -r requirements.txt


4. Add API Key
Create a .env file:

GOOGLE_API_KEY=your_api_key_here

Usage

Run the app: streamlit run project.py


Steps:
Upload Resume (PDF)
Paste Job Description
Click Analyze Resume

View:
ATS Score
Skills
Missing Skills
Strengths
Weaknesses
Suggestions

Sample Output

{
  "skills": ["Python", "SQL"],
  "missing_skills": ["Docker", "AWS"],
  "strengths": ["Problem solving"],
  "weaknesses": ["No cloud experience"],
  "resume_score": 80,
  "suggestions": ["Add cloud projects"]
}

Common Errors & Fixes
1.langchain_core.prompts error
pip install langchain langchain-core langchain-community

2.google.generativeai error
pip install google-generativeai

3.API Key issue
Check .env file
Restart app after adding key

Future Improvements
1.Multiple resume comparison
2.Resume ranking system
3.Download report (PDF)
4.UI enhancements

Author
Shamala Shivani
MCA Student | AI & Backend Developer
