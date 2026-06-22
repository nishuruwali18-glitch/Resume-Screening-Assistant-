import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

def generate_questions(resume_text, job_description):

    prompt = f"""
    Resume:
    {resume_text}

    Job Description:
    {job_description}

    Generate:
    - 5 Technical Questions
    - 5 Behavioral Questions
    """

    response = model.generate_content(prompt)

    return response.text