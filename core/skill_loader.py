import re
from pathlib import Path
from typing import Dict, Any, Tuple
import yaml
from config import get_skill_path

class SkillLoader:
    @staticmethod
    def load_skill_instructions(skill_key: str) -> Tuple[Dict[str, Any], str]:
        """
        Loads the SKILL.md file for the specified skill_key.
        Returns a tuple of (metadata_dict, body_markdown).
        """
        skill_dir = get_skill_path(skill_key)
        skill_file = skill_dir / "SKILL.md"
        
        if not skill_file.exists():
            return {
                "name": skill_key.replace("_", "-"),
                "description": f"Placeholder description for {skill_key}"
            }, f"# {skill_key.replace('_', ' ').title()}\nPlaceholder content because SKILL.md was not found."
            
        with open(skill_file, "r", encoding="utf-8") as f:
            content = f.read()
            
        # Parse YAML frontmatter
        # Typically formatted as:
        # ---
        # name: ...
        # description: ...
        # ---
        # body
        match = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", content, re.DOTALL)
        if match:
            frontmatter_raw = match.group(1)
            body = match.group(2).strip()
            try:
                metadata = yaml.safe_load(frontmatter_raw)
            except Exception:
                metadata = {}
        else:
            metadata = {}
            body = content.strip()
            
        # Standardize metadata keys
        if "name" not in metadata:
            metadata["name"] = skill_key.replace("_", "-")
        if "description" not in metadata:
            metadata["description"] = ""
            
        return metadata, body
