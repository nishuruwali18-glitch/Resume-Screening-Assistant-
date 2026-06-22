QUESTION_GENERATION_PROMPT = """
You are an expert interviewer.

Resume:
{resume}

Job Description:
{job_description}

Generate:
1. 5 Technical Questions
2. 5 Behavioral Questions

Return only the questions.
"""

EVALUATION_PROMPT = """
You are an interview coach.

Question:
{question}

Candidate Answer:
{answer}

Evaluate:

1. Score out of 10
2. Strengths
3. Weaknesses
4. Improved Answer
"""