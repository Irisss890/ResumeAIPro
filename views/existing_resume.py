import streamlit as st
from core.orchestrator import SkillOrchestrator
from utils.pdf_processor import PDFProcessor

def render_existing_resume_view(orchestrator: SkillOrchestrator):
    st.header("Option 1: I Already Have a Resume")
    st.write("Upload your existing PDF resume and paste the target job description to get an ATS optimization report and a tailored resume.")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("1. Upload Resume")
        uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])

    with col2:
        st.subheader("2. Target Job Description")
        job_description = st.text_area("Paste the job posting description here...", height=200)

    if st.button("Analyze & Refine Resume", type="primary"):
        if not uploaded_file:
            st.error("Please upload a resume PDF file.")
            return
        if not job_description.strip():
            st.error("Please paste the target job description.")
            return

        with st.status("Orchestrating AI Skills...", expanded=True) as status:
            # Step 1: Extract Text
            status.update(label="Step 1: Extracting text from PDF resume...", state="running")
            resume_text = PDFProcessor.extract_text_from_pdf(uploaded_file)
            
            # Step 2: Refine Resume Skill
            status.update(label="Step 2: Tailoring resume bullets to match job description...", state="running")
            refined_resume = orchestrator.refine_resume(resume_text, job_description)
            
            # Step 3: ATS Checker Skill
            status.update(label="Step 3: Calculating ATS score and extracting gaps...", state="running")
            ats_report = orchestrator.check_ats_score(refined_resume, job_description)
            
            status.update(label="All processes completed successfully!", state="complete")

        # Display Results
        st.success("Analysis complete!")
        
        # Dashboard columns
        m_col1, m_col2 = st.columns([1, 2])
        
        with m_col1:
            st.metric(label="ATS Score", value=f"{ats_report.get('score', 0)}%")
            st.progress(ats_report.get('score', 0) / 100)
            
        with m_col2:
            st.subheader("Missing Keywords")
            keywords = ats_report.get("missing_keywords", [])
            if keywords:
                st.write(", ".join([f"`{kw}`" for kw in keywords]))
            else:
                st.write("No major keywords missing!")

        st.subheader("Recommended Improvements")
        for imp in ats_report.get("improvements", []):
            st.markdown(f"- 📝 {imp}")

        st.subheader("Refined & Tailored Resume")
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
                file_name="tailored_resume.pdf",
                mime="application/pdf",
                key="dl_existing_pdf"
            )
            
        with dl_col2:
            st.download_button(
                label="Download as Markdown",
                data=refined_resume.encode("utf-8"),
                file_name="tailored_resume.md",
                mime="text/markdown",
                key="dl_existing_md"
            )
