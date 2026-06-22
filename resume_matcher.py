from google import genai
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def analyze_resume_match(resume_text, job_description):

    prompt = f"""
Compare the resume against the job description.

Resume:
{resume_text}

Job Description:
{job_description}

Return ONLY valid JSON in this format:

{{
    "match_score": 0,
    "strengths": [],
    "missing_skills": [],
    "recommendations": []
}}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    result = response.text.strip()

    # Remove markdown code fences if Gemini adds them
    result = result.replace("```json", "")
    result = result.replace("```", "")
    result = result.strip()

    return json.loads(result)