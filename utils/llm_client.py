import os
import json
from typing import Dict, Any, List
from google import genai
from google.genai import types
from config import GEMINI_API_KEY, DEFAULT_MODEL

class LLMClient:
    def __init__(self):
        self.api_key = GEMINI_API_KEY
        if self.api_key:
            self.client = genai.Client(api_key=self.api_key)
        else:
            self.client = None
            
    def generate_completion(self, system_instruction: str, user_prompt: str) -> str:
        """
        Generates text completion using the Gemini API.
        If no API key is configured, falls back to mocked response generation.
        """
        if not self.api_key or not self.client:
            return self._generate_mock_completion(user_prompt)
            
        try:
            response = self.client.models.generate_content(
                model=DEFAULT_MODEL,
                contents=user_prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction
                )
            )
            return response.text
        except Exception as e:
            import sys
            print(f"Error communicating with Gemini API: {str(e)}", file=sys.stderr)
            return self._generate_mock_completion(user_prompt)

    def _generate_mock_completion(self, user_prompt: str) -> str:
        """
        Generates structured mock outputs based on the type of prompt.
        """
        prompt_lower = user_prompt.lower()
        
        # Check if the prompt is for ATS Score Checking
        if "ats" in prompt_lower or "score" in prompt_lower:
            mock_ats_report = {
                "score": 78,
                "missing_keywords": ["CI/CD pipelines", "Kubernetes orchestration", "Microservices architecture", "Unit testing frameworks"],
                "improvements": [
                    "Format job titles to bold for better readability.",
                    "Add concrete metric results for your impact in the current role.",
                    "Condense the professional summary section to 3 impactful sentences."
                ]
            }
            return json.dumps(mock_ats_report, indent=2)
            
        # Check if prompt is for Resume Refining / Tailoring
        elif "refine" in prompt_lower or "tailor" in prompt_lower:
            return """# John Doe
Email: john.doe@example.com | Phone: +1-555-0199 | GitHub: github.com/johndoe

## Professional Summary
Innovative Software Engineer with 4+ years of experience designing and deploying scalable web services and cloud-native architectures. Proven expertise in PyTorch model training and optimizing API throughput.

## Skills
- Languages: Python, Go, SQL, JavaScript
- Frameworks: Streamlit, FastAPI, Flask, React
- Tools & DevOps: Docker, Kubernetes, AWS, Git, CI/CD

## Experience
**Senior Software Engineer** | TechCorp (2022 - Present)
- Designed and built a dynamic data orchestration pipeline using **FastAPI** and **Docker**, reducing execution runtime by 35%.
- Led a team of 3 developers to construct a clean modular project structure for internal machine learning dashboard applications.
- Integrated automated code quality validation systems, improving test coverage by 20%.

**Software Engineer** | AppSoft Solutions (2020 - 2022)
- Replaced outdated legacy web apps with modern responsive SPAs, increasing user satisfaction by 40%.
- Documented API guidelines, significantly accelerating developer onboarding times.
"""

        # Check if prompt is for Resume Building
        elif "build" in prompt_lower or "personal information" in prompt_lower:
            return """# John Doe
Email: john.doe@example.com | Phone: +1-555-0199

## Education
- B.S. in Computer Science | State University (2016-2020)

## Skills
- Python, SQL, JavaScript, HTML/CSS, Git, Docker

## Experience
**Software Developer Intern** | DevStudio (2019-2020)
- Assisted in developing web applications and database schema migrations.
"""

        return "Mock Response: Success."
