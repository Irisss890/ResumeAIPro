import sys
from pathlib import Path

# Add current directory to python path
current_dir = Path(__file__).parent.resolve()
sys.path.append(str(current_dir))

from utils.pdf_processor import PDFProcessor

# Read README.md
readme_path = current_dir / "README.md"
if not readme_path.exists():
    print(f"Error: README.md not found at {readme_path}")
    sys.exit(1)

with open(readme_path, "r", encoding="utf-8") as f:
    readme_text = f.read()

# Build documentation text
doc_text = f"""# ResumeAI Pro - Project Documentation
Generated: July 2026

## 🎯 Project Overview
This document serves as the comprehensive technical documentation for the ResumeAI Pro system, detailing its features, metrics, architecture, and instructions.

{readme_text}
"""

# Compile PDF
print("Compiling project documentation PDF using FPDF2...")
try:
    pdf_bytes = PDFProcessor.generate_pdf_from_text(doc_text)
    
    # Save PDF
    output_path = current_dir / "ResumeAIPro_Documentation.pdf"
    with open(output_path, "wb") as f:
        f.write(pdf_bytes)
    print(f"Success! Documentation PDF generated at: {output_path}")
except Exception as e:
    print(f"Failed to generate PDF: {e}")
    sys.exit(1)
