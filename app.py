import streamlit as st
from resume_parser import extract_resume_text
from interview_generator import generate_questions
from resume_matcher import analyze_resume_match

st.set_page_config(
    page_title="AI Interview Preparation Assistant",
    layout="wide"
)

st.title("🤖 AI Interview Preparation Assistant")

st.markdown(
    """
    Upload your resume and paste a job description.
    Analyze your profile and generate personalized interview questions.
    """
)

# Session State
if "analysis_complete" not in st.session_state:
    st.session_state.analysis_complete = False

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if "match_data" not in st.session_state:
    st.session_state.match_data = None

# Upload Resume
uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

# Job Description
job_description = st.text_area(
    "Paste Job Description",
    height=250
)

# ANALYZE BUTTON
if st.button("🔍 Analyze Resume"):

    if uploaded_file is None:
        st.error("Please upload a resume.")
        st.stop()

    if not job_description.strip():
        st.error("Please paste a job description.")
        st.stop()

    with st.spinner("Analyzing Resume..."):

        resume_text = extract_resume_text(uploaded_file)

        st.session_state.resume_text = resume_text

        match_data = analyze_resume_match(
            resume_text,
            job_description
        )

        st.session_state.match_data = match_data
        st.session_state.analysis_complete = True

# SHOW ANALYSIS RESULTS
if st.session_state.analysis_complete:

    match_data = st.session_state.match_data

    st.divider()

    st.subheader("📊 Resume Match Analysis")

    try:

        st.metric(
            label="Resume Match Score",
            value=f"{match_data['match_score']}%"
        )

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("✅ Strengths")

            for strength in match_data["strengths"]:
                st.success(strength)

        with col2:
            st.subheader("⚠️ Missing Skills / Weaknesses")

            for weakness in match_data["missing_skills"]:
                st.warning(weakness)

        st.subheader("📌 Recommendations")

        for recommendation in match_data["recommendations"]:
            st.info(recommendation)

    except Exception:
        st.write(match_data)

    st.divider()

    # QUESTION GENERATION BUTTON
    if st.button("🎯 Generate Interview Questions"):

        with st.spinner("Generating Questions..."):

            questions = generate_questions(
                st.session_state.resume_text,
                job_description
            )

        st.subheader("📝 Personalized Interview Questions")

        st.write(questions)