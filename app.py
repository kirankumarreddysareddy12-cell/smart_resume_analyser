import streamlit as st
from nlp.text_extractor import extract_text
from nlp.resume_parser import parse_resume
from nlp.skill_engine import extract_skills
from services.scoring import calculate_score
from services.recommendations import recommend
from models.resume_classifier import predict_level

st.set_page_config("AI Resume Analyzer")

st.title("🤖 Smart Resume Analyzer")

file = st.file_uploader("Upload Resume (PDF)", type="pdf")

if file:
    text = extract_text(file)

    info = parse_resume(text)
    skills = extract_skills(text)
    score = calculate_score(skills)
    level = predict_level(len(skills))
    recs = recommend(skills)

    st.subheader("Candidate Info")
    st.write(info)

    st.subheader("Skills Found")
    st.write(skills)

    st.subheader("Resume Score")
    st.progress(score)
    st.write(score, "%")

    st.subheader("Career Level")
    st.success(level)

    st.subheader("Recommended Courses")
    for r in recs:
        st.write("•", r)
