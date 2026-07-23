import streamlit as st
from core.orchestrator import SkillOrchestrator
from views.existing_resume import render_existing_resume_view
from views.new_resume import render_new_resume_view

# Page Config
st.set_page_config(
    page_title="ResumeAI Pro - Intelligent Resume Orchestration",
    page_icon="📄",
    layout="wide"
)

# Header
st.title("📄 ResumeAI Pro")
st.subheader("Orchestrated AI Skills for Professional Resumes & ATS Matching")
st.write("Optimize your career opportunities by tailoring your resume for ATS platforms and matching specific job requirements using programmatic skill orchestration.")

# Initialize Skill Orchestrator
@st.cache_resource
def get_orchestrator():
    return SkillOrchestrator()

orchestrator = get_orchestrator()

# Main tab navigation
tab1, tab2 = st.tabs(["Option 1: I Already Have a Resume", "Option 2: I Need to Create a Resume"])

with tab1:
    render_existing_resume_view(orchestrator)

with tab2:
    render_new_resume_view(orchestrator)

# Footer
st.markdown("---")
