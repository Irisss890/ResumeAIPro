import streamlit as st
from core.orchestrator import SkillOrchestrator
from utils.pdf_processor import PDFProcessor

def render_new_resume_view(orchestrator: SkillOrchestrator):
    st.header("Option 2: I Need to Create a Resume")
    st.write("Enter your profile details below to generate an ATS-optimized resume from scratch.")

    # Accordion Sections for Profile Inputs
    with st.expander("1. Personal Details", expanded=True):
        full_name = st.text_input("Full Name", placeholder="John Doe")
        email = st.text_input("Email", placeholder="john.doe@example.com")
        phone = st.text_input("Phone Number", placeholder="+1-555-0199")
        links = st.text_input("Professional Links (LinkedIn / GitHub)", placeholder="linkedin.com/in/johndoe")

    with st.expander("2. Education"):
        university = st.text_input("University / Institute", placeholder="State University")
        degree = st.text_input("Degree & Major", placeholder="B.S. in Computer Science")
        grad_year = st.text_input("Graduation Year", placeholder="2024")

    with st.expander("3. Work Experience"):
        company = st.text_input("Company Name", placeholder="TechCorp")
        role = st.text_input("Role / Title", placeholder="Software Engineer")
        exp_dates = st.text_input("Dates / Duration", placeholder="2022 - Present")
        exp_bullets = st.text_area("Responsibilities & Impact (one per line)", placeholder="Developed core data APIs\nLed transition to cloud infra")

    with st.expander("4. Projects & Skills"):
        project_title = st.text_input("Project Name", placeholder="ResumeAI Pro Dashboard")
        project_desc = st.text_area("Project Description", placeholder="Streamlit application to optimize resume processes.")
        skills = st.text_area("Key Skills (comma separated)", placeholder="Python, Streamlit, Git, Docker, Kubernetes")

    with st.expander("5. Target Job Description"):
        job_description = st.text_area("Paste target job posting here...", height=150)

    if st.button("Build & Optimize Resume", type="primary"):
        if not full_name:
            st.error("Please fill in at least your Full Name.")
            return
        if not job_description.strip():
            st.error("Please paste the target job description to customize your resume.")
            return

        user_details = {
            "personal_info": {
                "name": full_name,
                "email": email,
                "phone": phone,
                "links": links
            },
            "education": {
                "university": university,
                "degree": degree,
                "grad_year": grad_year
            },
            "experience": {
                "company": company,
                "role": role,
                "dates": exp_dates,
                "bullets": exp_bullets.split("\n")
            },
            "projects": {
                "title": project_title,
                "description": project_desc
            },
            "skills": [s.strip() for s in skills.split(",") if s.strip()]
        }

        with st.status("Building & Tailoring Resume...", expanded=True) as status:
            # Step 1: Build Resume
            status.update(label="Step 1: Constructing resume template structure...", state="running")
            built_resume = orchestrator.build_resume(user_details)

            # Step 2: Refine Resume
            status.update(label="Step 2: Tailoring content to target job posting...", state="running")
            refined_resume = orchestrator.refine_resume(built_resume, job_description)

            # Step 3: ATS Score Check
            status.update(label="Step 3: Evaluating ATS compatibility and match score...", state="running")
            ats_report = orchestrator.check_ats_score(refined_resume, job_description)

            status.update(label="Resume generated and optimized successfully!", state="complete")

        # Results Display
        st.success("Resume Built Successfully!")

        m_col1, m_col2 = st.columns([1, 2])
        
        with m_col1:
            st.metric(label="ATS Match Score", value=f"{ats_report.get('score', 0)}%")
            st.progress(ats_report.get('score', 0) / 100)
            
        with m_col2:
            st.subheader("ATS Recommendations")
            for imp in ats_report.get("improvements", []):
                st.markdown(f"- 💡 {imp}")

        st.subheader("Your Generated Resume")
        st.markdown(refined_resume)

        # Download options
        st.markdown("---")
        st.write("### Download Options")
        dl_col1, dl_col2 = st.columns(2)
        
        with dl_col1:
            pdf_bytes = PDFProcessor.generate_pdf_from_text(refined_resume)
            st.download_button(
                label="Download as PDF",
                data=pdf_bytes,
                file_name="generated_resume.pdf",
                mime="application/pdf",
                key="dl_new_pdf"
            )
            
        with dl_col2:
            st.download_button(
                label="Download as Markdown",
                data=refined_resume.encode("utf-8"),
                file_name="generated_resume.md",
                mime="text/markdown",
                key="dl_new_md"
            )
