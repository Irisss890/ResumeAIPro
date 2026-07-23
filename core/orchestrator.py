import json
from typing import Dict, Any, List
from core.skill_loader import SkillLoader
from utils.llm_client import LLMClient

class SkillOrchestrator:
    def __init__(self):
        self.skill_loader = SkillLoader()
        self.llm_client = LLMClient()

    def build_resume(self, user_details: Dict[str, Any]) -> str:
        """
        Uses the Resume Builder Skill to construct a structured resume in the ATS-safe 'Jack Ryan' format.
        """
        # Load skill instructions
        meta, instructions = self.skill_loader.load_skill_instructions("resume_builder")
        
        # Build prompt
        prompt = f"""
        Analyze the following user profile details and construct a highly polished, professional resume in Markdown format.
        
        USER DETAILS:
        {json.dumps(user_details, indent=2)}
        """
        
        # Override and enforce Jack Ryan format rules
        override_instructions = instructions + (
            "\n\nCRITICAL FORMATTING OVERRIDE (Jack Ryan Format):\n"
            "You MUST format this resume strictly according to the 'Jack Ryan' layout rules:\n"
            "1. SINGLE-COLUMN LAYOUT: The resume must be strictly single-column. Do NOT use any side-by-side columns, grids, or HTML/Markdown tables.\n"
            "2. ATS-SAFE STRUCTURE: Use standard top-to-bottom and left-to-right flow. Use clean Markdown headings (e.g. # Name, ## Section, ### Job Title).\n"
            "3. NO VISA STATUS: Do NOT include any sensitive visa status information (such as OPT, CPT, H1B, citizenship status, etc.) to prevent automatic filtering.\n"
            "4. QUANTIFIABLE IMPACT: Every experience bullet point must start with a strong action verb and focus on quantifiable achievements and business impact (e.g. 'reduced latency by 20%').\n"
            "5. NO PLACEHOLDERS: Output the complete resume document. Do not output recommendations, summaries, or before/after comparison blocks. Start directly with the candidate's contact information."
        )
        
        # Call LLM with skill instructions
        return self.llm_client.generate_completion(
            system_instruction=override_instructions,
            user_prompt=prompt
        )

    def refine_resume(self, resume_text: str, job_description: str) -> str:
        """
        Uses the Resume Refiner Skill to tailor the resume for the job description.
        """
        # Load skill instructions
        meta, instructions = self.skill_loader.load_skill_instructions("resume_refiner")
        
        # Build prompt
        prompt = f"""
        Refine the following resume to align with the provided job description. Ensure all accomplishments are preserved, but tailored to show relevant skills and impact.
        
        RESUME:
        {resume_text}
        
        JOB DESCRIPTION:
        {job_description}
        """
        
        # Override and enforce Jack Ryan format rules
        override_instructions = instructions + (
            "\n\nCRITICAL FORMATTING OVERRIDE (Jack Ryan Format):\n"
            "You MUST format and refine this resume strictly according to the 'Jack Ryan' layout rules:\n"
            "1. SINGLE-COLUMN LAYOUT: The resume must be strictly single-column. Do NOT use any side-by-side columns, grids, or HTML/Markdown tables.\n"
            "2. ATS-SAFE STRUCTURE: Use standard top-to-bottom and left-to-right flow. Use clean Markdown headings (e.g. # Name, ## Section, ### Job Title).\n"
            "3. NO VISA STATUS: Do NOT include any sensitive visa status information (such as OPT, CPT, H1B, citizenship status, etc.) to prevent automatic filtering.\n"
            "4. QUANTIFIABLE IMPACT: Every experience bullet point must start with a strong action verb and focus on quantifiable achievements and business impact (e.g. 'reduced latency by 20%').\n"
            "5. TAILORED KEYWORDS: Intelligently integrate and mirror keywords from the job description into the resume while maintaining complete truthfulness.\n"
            "6. COMPLETE OUTPUT ONLY: Output ONLY the final, complete, fully tailored resume in Markdown format. Do NOT output a changes report, comparison checklist, or before/after comparison blocks. The output must start directly with the candidate's name and contact information."
        )
        
        # Call LLM with skill instructions
        return self.llm_client.generate_completion(
            system_instruction=override_instructions,
            user_prompt=prompt
        )

    def check_ats_score(self, resume_text: str, job_description: str) -> Dict[str, Any]:
        """
        Uses the ATS Score Checker Skill to run a strict, rigorous compatibility scan.
        """
        # Load skill instructions
        meta, instructions = self.skill_loader.load_skill_instructions("ats_checker")
        
        # Build prompt enforcing extreme strictness and Jack Ryan format checks
        prompt = f"""
        You are a highly critical, strict corporate Applicant Tracking System (ATS) parser and resume auditor. 
        Perform a rigorous line-by-line audit of the following RESUME against the target JOB DESCRIPTION. 
        Do not give easy passing scores. Most resumes fail automated screening; your score must reflect this reality.

        Audit the resume specifically against these "Jack Ryan" and ATS-safe standards:
        1. SINGLE-COLUMN LAYOUT: Check if there are any side-by-side columns, tables, grids, text boxes, or sidebars. A resume must be strictly single-column. Penalize heavily if any are detected.
        2. NO VISA STATUS: Check if there is any mention of visa status (e.g., OPT, CPT, H1B, work authorization). If present, flag as a critical improvement and penalize the score.
        3. QUANTIFIABLE RESULTS: Verify if every job experience bullet point contains concrete metrics, percentages, or dollar amounts showing business impact (e.g. "reduced latency by 35%" vs "helped improve latency"). Penalize generic duty-based bullets lacking numbers.
        4. ACTION VERBS: Ensure every bullet point starts with a strong, active verb (e.g., "orchestrated", "engineered", "optimized" vs "responsible for", "assisted").
        5. KEYWORD MATCHING: Conduct a strict keyword analysis. Extract all technical skills, programming languages, libraries, tools, and methodologies required in the JOB DESCRIPTION. Check if they are explicitly listed in the RESUME. Penalize missing or paraphrased keywords.

        Provide a JSON response with the following keys:
        - "score": (integer from 0 to 100 representing a highly strict rating. Be exceptionally critical: 0-50 for major gaps/formatting issues, 50-70 for average resumes, 70-85 for strong matches, and 85+ ONLY for perfect alignment with no formatting flaws and rich metrics)
        - "missing_keywords": (list of strings representing required technologies, skills, or methodologies from the Job Description that are missing from the resume)
        - "improvements": (list of strings representing structural, layout, or content issues found in the resume—specifically highlighting weak verbs, missing numbers, formatting violations, or visa mentions)
        
        RESUME:
        {resume_text}
        
        JOB DESCRIPTION:
        {job_description}
        """
        
        # Call LLM with skill instructions
        response_text = self.llm_client.generate_completion(
            system_instruction=instructions + "\nReturn strictly JSON without markdown wrappers.",
            user_prompt=prompt
        )
        
        # Parse JSON output
        try:
            # Strip potential markdown formatting if returned by API
            clean_json = response_text.replace("```json", "").replace("```", "").strip()
            
            # Locate the bounds of the JSON object to bypass prepended warnings/conversational text
            start_idx = clean_json.find('{')
            end_idx = clean_json.rfind('}')
            if start_idx != -1 and end_idx != -1 and end_idx > start_idx:
                clean_json = clean_json[start_idx:end_idx + 1]
                
            return json.loads(clean_json)
        except Exception:
            # Safe fallback dictionary if parsing fails
            return {
                "score": 65,
                "missing_keywords": ["Unknown / Failed to parse output"],
                "improvements": ["Review resume format to make it clean and machine-readable."]
            }
