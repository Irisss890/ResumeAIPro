import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()

# Base paths
BASE_DIR = Path(__file__).resolve().parent

# Global Gemini agent skills path
GLOBAL_SKILLS_PATH = Path(r"C:\Users\siri bharathi\.gemini\config\skills")

# Workspace skills path (fallback)
WORKSPACE_SKILLS_PATH = Path(r"c:\Users\siri bharathi\skills-Antigravity\ResumeSkills\skills")

# Specific skill paths
SKILL_PATHS = {
    "resume_builder": {
        "global": GLOBAL_SKILLS_PATH / "resume-section-builder",
        "workspace": WORKSPACE_SKILLS_PATH / "resume-section-builder"
    },
    "resume_refiner": {
        "global": GLOBAL_SKILLS_PATH / "resume-tailor",
        "workspace": WORKSPACE_SKILLS_PATH / "resume-tailor"
    },
    "ats_checker": {
        "global": GLOBAL_SKILLS_PATH / "resume-ats-optimizer",
        "workspace": WORKSPACE_SKILLS_PATH / "resume-ats-optimizer"
    }
}

def get_skill_path(skill_key: str) -> Path:
    """
    Returns the resolved path of a skill.
    Checks the global path first, then falls back to the workspace path.
    """
    paths = SKILL_PATHS.get(skill_key)
    if not paths:
        raise ValueError(f"Unknown skill key: {skill_key}")
    
    if paths["global"].exists():
        return paths["global"]
    elif paths["workspace"].exists():
        return paths["workspace"]
    else:
        # If neither exists, default to workspace path for scaffolding
        return paths["workspace"]

# LLM Configurations
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "gemini-2.0-flash")

