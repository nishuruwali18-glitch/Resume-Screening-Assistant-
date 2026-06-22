from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_questions(resume_text, job_description):

    prompt = f"""
    You are an expert interviewer.

    Resume:
    {resume_text}

    Job Description:
    {job_description}

    Generate:
    5 Resume-Based Questions
    5 Technical Questions
    5 Behavioral Questions

    Format them clearly.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text