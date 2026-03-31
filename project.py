import streamlit as st
from typing import List
from pydantic import BaseModel, Field
from langchain_community.document_loaders import PyPDFLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os
import pdfplumber

# load API key
load_dotenv()


# Pydantic 

class ResumeAnalysis(BaseModel):
    skills: List[str] = Field(description='Skills found in the resume')
    missing_skills: List[str] = Field(description='Skills missing compared to job description')
    strengths: List[str] = Field(description='Candidate Strengths')
    weaknesses: List[str] = Field(description='Weaknesses or gaps in the resume')
    resume_score: int = Field(description='ATS score from 0 to 100')
    suggestions: List[str] = Field(description='Suggestions to improve resume')

#helper function

def format_list(items):
    return "\n".join([f"{i+1}. {item}" for i, item in enumerate(items)])


# Load Resume
def load_resume(uploaded_file):
    text = ""
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text


# Streamlit 

st.set_page_config(page_title="AI Resume Analyzer")
st.title("AI Resume Screening Agent")

resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

# job description
jd_text = st.text_area("Paste Job Description Here", height=200)


# Main Logic

if st.button("Analyze Resume"):

    if resume_file and jd_text.strip():

        resume_content = load_resume(resume_file)

        RESUME_ANALYSIS_PROMPT = """
        You are an ATS (Application Tracking System).

        Analyze the resume strictly against the job description.

        Rules:
        - Extract only real skills from the resume
        - Compare with job description
        - Identify missing skills
        - Provide strengths and weaknesses
        - Give ATS score (0 to 100)
        - Give improvement suggestions

        Resume:
        {resume_content}

        Job Description:
        {jd_content}
        """

        prompt = PromptTemplate.from_template(RESUME_ANALYSIS_PROMPT)

        final_prompt = prompt.format(
            resume_content=resume_content,
            jd_content=jd_text
        )

        # LLM
        llm = ChatGoogleGenerativeAI(
            api_key=os.getenv("GOOGLE_API_KEY"),
            model="gemini-2.5-flash",
            temperature=0
        )

        structured_llm = llm.with_structured_output(ResumeAnalysis)

        with st.spinner("Analyzing..."):
            response = structured_llm.invoke(final_prompt)

        result = response.model_dump()

        
     
        # Results
        st.subheader("ATS Score")
        st.metric(label="Score", value=result["resume_score"])

        st.subheader("Skills Found")
        st.text(format_list(result["skills"]))

        st.subheader("Missing Skills")
        st.text(format_list(result["missing_skills"]))

        st.subheader("Strengths")
        st.text(format_list(result["strengths"]))

        st.subheader("Weaknesses")
        st.text(format_list(result["weaknesses"]))

        st.subheader("Suggestions")
        st.text(format_list(result["suggestions"]))

    else:
        st.warning("Please upload resume and paste job description.")