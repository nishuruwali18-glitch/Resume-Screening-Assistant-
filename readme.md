# AI Interview Preparation Assistant

## Overview

AI Interview Preparation Assistant is an AI-powered web application that helps candidates prepare for interviews by analyzing their resume against a job description, identifying strengths and skill gaps, and generating personalized interview questions.

The application leverages Google's Gemini API and Streamlit to provide an interactive interview preparation experience.

---

## Features

### Resume Analysis

* Upload a PDF resume
* Extracts resume content automatically
* Compares resume against a target job description

### Resume Match Score

* Generates a resume-job match percentage
* Identifies key strengths
* Highlights missing skills
* Provides personalized recommendations

### Interview Question Generation

Generates:

* Resume-based questions
* Technical questions
* Behavioral questions
* Role-specific questions

### AI-Powered Insights

* Skill gap analysis
* Resume improvement suggestions
* Personalized interview preparation guidance

---

## Tech Stack

### Frontend

* Streamlit

### Backend

* Python

### AI Model

* Gemini 2.5 Flash API

### Libraries

* google-genai
* python-dotenv
* pypdf
* streamlit

---

## Project Structure

```text
AI-Interview-Prep-Assistant/

├── app.py
├── resume_parser.py
├── resume_matcher.py
├── interview_generator.py
├── .env
├── requirements.txt
├── README.md
└── sample_resume.pdf
```

---

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd AI-Interview-Prep-Assistant
```

### 2. Create a Virtual Environment (Recommended)

```bash
python3 -m venv venv
```

Activate the environment:

**Mac/Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

or

```bash
pip install streamlit
pip install pypdf
pip install python-dotenv
pip install google-genai
```

---

## Creating the .env File

### Step 1: Create the File

In the project root directory:

```bash
touch .env
```

### Step 2: Add Your Gemini API Key

Open the file and add:

```text
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

Example:

```text
GEMINI_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

### Step 3: Save the File

Your project structure should now look like:

```text
AI-Interview-Prep-Assistant/

├── .env
├── app.py
├── interview_generator.py
├── resume_matcher.py
├── resume_parser.py
└── README.md
```

### Important

Do not commit the `.env` file to GitHub.

Create a `.gitignore` file and add:

```text
.env
__pycache__/
*.pyc
venv/
```

---

## Getting a Gemini API Key

1. Visit Google AI Studio:
   https://aistudio.google.com/app/apikey

2. Sign in with your Google account.

3. Create a new API key.

4. Copy the generated key.

5. Paste it into your `.env` file.

---

## Running the Application

Start the Streamlit server:

```bash
python3 -m streamlit run app.py
```

The application will launch in your browser automatically.

---

## How to Use

### Step 1

Upload your resume in PDF format.

### Step 2

Paste the job description of the position you are targeting.

### Step 3

Click **Analyze Resume**.

The system will generate:

* Resume Match Score
* Strengths
* Missing Skills
* Recommendations

### Step 4

Click **Generate Interview Questions**.

The system will generate:

* Resume-based questions
* Technical questions
* Behavioral questions
* Role-specific questions

---

## Future Enhancements

* Mock Interview Mode
* AI Answer Evaluation
* STAR Method Coaching
* Interview Readiness Score
* PDF Report Generation
* Interview Performance Dashboard
* Voice-Based Mock Interviews
* Company-Specific Interview Preparation

---

## Resume Project Description

Built an AI-powered Interview Preparation Assistant using Python, Streamlit, and Gemini API that analyzes resumes against job descriptions, identifies skill gaps, generates personalized interview questions, and provides actionable career recommendations.

---

## Author

Nishant Ruwali
