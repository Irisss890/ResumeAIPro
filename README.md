# 📄 ResumeAI Pro

[![Streamlit App](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)](https://streamlit.io)
[![Google Gemini](https://img.shields.io/badge/Google%20Gemini-8E75C2?style=for-the-badge&logo=google-gemini&logoColor=white)](https://deepmind.google/technologies/gemini)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FPDF2](https://img.shields.io/badge/PDF_Generation-FPDF2-emerald?style=for-the-badge)](https://github.com/py-pdf/fpdf2)

ResumeAI Pro is an enterprise-grade, multi-agent Streamlit application designed to programmatically orchestrate specialized AI skills using the **Google GenAI SDK (`gemini-2.0-flash`)** to construct, tailor, and strictly audit professional resumes.

The application operates under the recruiter-preferred **"Jack Ryan" Resume Format** standard, producing strictly single-column, ATS-safe, metrics-driven documents.

---

## 🎨 Visual System Architecture & Data Flow

Below is the orchestration blueprint illustrating how user inputs are processed sequentially across three distinct AI skills to yield a highly tailored, ATS-compliant PDF and Markdown resume.

```mermaid
graph TD
    %% Define User Entry Points
    UserExisting[Option 1: Upload PDF Resume] -->|Extract Text via PyPDF| Extractor[PDF text extractor]
    UserNew[Option 2: Input Profile Details] -->|JSON Construction| BuilderSkill[1. Skill: Resume Section Builder]
    
    %% Orchestration Pipeline
    Extractor -->|Raw Resume Text| RefinerSkill
    BuilderSkill -->|Structured 'Jack Ryan' Markdown| RefinerSkill[2. Skill: Resume Refiner & Tailor]
    
    %% Target Inputs
    JobDesc[Target Job Description] -->|Context Matching| RefinerSkill
    JobDesc -->|Keyword Check| ATSChecker[3. Skill: ATS Score Checker]
    
    %% Tailoring to Audit
    RefinerSkill -->|Tailored Resume Markdown| ATSChecker
    
    %% Audit Report & Generation
    ATSChecker -->|Strict Grading & Recommendations| Dashboard[Interactive Streamlit Dashboard]
    
    %% Exports
    Dashboard -->|Compile & Clean Unicode| PDFEngine[FPDF2 Document Engine]
    Dashboard -->|Save Direct| MarkdownExport[Raw Markdown File]
    PDFEngine -->|Download| FinalPDF[tailored_resume.pdf]
    MarkdownExport -->|Download| FinalMD[tailored_resume.md]

    %% Styles
    classDef primary fill:#4A90E2,stroke:#357ABD,stroke-width:2px,color:#fff;
    classDef skill fill:#8E75C2,stroke:#7053A3,stroke-width:2px,color:#fff;
    classDef success fill:#2ECC71,stroke:#27AE60,stroke-width:2px,color:#fff;
    classDef warning fill:#F39C12,stroke:#D35400,stroke-width:2px,color:#fff;
    
    class UserExisting,UserNew primary;
    class BuilderSkill,RefinerSkill,ATSChecker skill;
    class FinalPDF,FinalMD success;
    class Dashboard warning;
```

---

## ⚡ The Programmatic AI Skills

ResumeAI Pro programmatically loads and executes three dedicated agent skills stored in the system. Each skill is governed by distinct guidelines:

### 1. Resume Section Builder (`resume-section-builder`)
*   **Role**: Constructing structured resume frameworks.
*   **Aesthetics**: Reorders resume sections based on candidate experience level (e.g., placing education at the top for recent grads, and professional experience for senior executives).
*   **Formatting Rules**: Imposes the single-column "Jack Ryan" constraint. No tables, sidebars, grids, or visual rating indicators (e.g., skill bars) are allowed, as these block standard ATS parsers.

### 2. Resume Refiner & Tailor (`resume-tailor`)
*   **Role**: Aligning experiences with the target job posting.
*   **Rule of Truth**: Restructured to highlight relevant accomplishments *without* fabricating experiences or falsifying job titles.
*   **Optimization**: Moves highly relevant historical jobs or bullets to the top, rewrites generic responsibilities to highlight job-description-aligned action verbs, and injects required keywords naturally.

### 3. ATS Score Checker (`resume-ats-optimizer`)
*   **Role**: A critical, non-lenient automated auditing agent.
*   **Verification**: Evaluates keyword density, checks if experience bullets are metric-backed (numbers, percentages, dollar values), and scans for formatting red flags.

---

## 📊 Strict ATS Scoring Rubric Matrix

The scoring checker skill grades resumes strictly to reflect real-world hiring filters. Average resumes rarely score above a `60%`.

### Scoring Categories
| Score Range | Classification | Description / ATS Filter Result |
| :--- | :--- | :--- |
| **85% - 100%** | **Perfect Match** | Fully quantified bullet points, exact technical and functional keyword alignment, and 100% compliant formatting. |
| **70% - 84%** | **Strong Match** | High keyword alignment, but minor formatting suggestions or some bullets lack quantifiable metrics. |
| **50% - 69%** | **Average Resume** | Passable structure, but fails to include critical keywords or relies heavily on soft-skills over metrics. |
| **0% - 49%** | **Major Gaps / Rejected** | Detected side-by-side columns, tables, visa statuses, or lacks action-verb-oriented bullet points. |

### Penalty & Bonus Guide
*   **Side-by-Side Columns / Tables / Text Boxes**: `-30%` (Critical layout failure).
*   **Visa Status Mentioned (e.g., OPT/CPT/H1B)**: `-15%` (Filters out candidates early).
*   **Metric-Backed Bullets**: `+10%` per bullet containing business impact metrics.
*   **Action Verbs**: `+5%` for using active verbs (*engineered*, *orchestrated*) instead of passive phrases (*responsible for*).
*   **Synonym Misalignment (e.g. "risk mitigation" vs "risk management")**: `-5%` (Enforces exact-phrase matching for strict parsers).

---

## 🛠️ Document Engine Mechanics (PDF Compiler)

The PDF rendering engine is written programmatically on top of `fpdf2` in [pdf_processor.py](file:///c:/Users/siri%20bharathi/skills-Antigravity/ResumeAIPro/utils/pdf_processor.py). Instead of using rich graphics that break parser readers, it uses clean, standard typography:

```
[Markdown Input] ──> [Unicode Sanitizer] ──> [Parser Loop] ──> [FPDF2 Canvas]
                                                                     │
  • MM/YYYY Date Alignments ◄────────────────────────────────────────┤
  • Bold Tag Strip (* -> FontStyle) ◄────────────────────────────────┤
  • Thin Section Divider Lines (0.2pt) ◄─────────────────────────────┘
```

1.  **Unicode Sanitization**: Copy-pasting text from modern tools introduces non-standard characters (e.g., Smart Quotes `\u201c`, Em Dash `\u2014`, Bullet point characters `\u2022`). The engine translates these to Latin-1 compatible counterparts to prevent compilation crashes.
2.  **Typography Scale**:
    *   **Candidate Name / Title**: `18pt` Helvetica Bold (centered/top)
    *   **Section Headers (##)**: `13pt` Helvetica Bold. Each section header automatically triggers a horizontal line separation (`pdf.line(...)`) for visual structure.
    *   **Job Sub-Headers (###)**: `10.5pt` Helvetica Bold.
    *   **Body & Bullets**: `10pt` Helvetica Regular with `15mm` margins.
3.  **Page Break Safety**: Automatically margins page breaks at `15mm` to avoid chopped text or dangling bullet points.

---

## 💻 Directory Structure

```
ResumeAIPro/
├── app.py                      # Main Streamlit Dashboard UI
├── config.py                   # Environment config & programmatic paths
├── requirements.txt            # Project dependencies (google-genai, fpdf2, etc.)
├── generate_doc.py             # Script to compile README to a PDF document
├── ResumeAIPro_Documentation.pdf # Programmatically generated PDF documentation
├── core/
│   ├── orchestrator.py         # Multi-agent prompt injection and flow orchestrator
│   └── skill_loader.py         # Loads frontmatter & body instructions from SKILL.md
├── utils/
│   ├── pdf_processor.py        # Extract PDF text / compile Markdown to PDF (fpdf2)
│   └── llm_client.py           # Resilient google-genai wrapper with offline fallbacks
└── views/
    ├── existing_resume.py      # Option 1 View (Upload & Optimize PDF Resume)
    └── new_resume.py           # Option 2 View (Interactive Multi-step Resume Builder)
```

---

## 🚀 Quick Start

### 1. Prerequisites
Ensure you have **Python 3.10+** installed.

### 2. Installation
Clone the repository, initialize your virtual environment, and install dependencies:
```bash
python -m venv .venv
Source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. API Key Configuration
Create a `.env` file in the root folder:
```env
GEMINI_API_KEY="your-google-gemini-api-key"
DEFAULT_MODEL="gemini-2.0-flash"
```

### 4. Running the Dashboard
```bash
streamlit run app.py
```

### 5. Generating Documentation PDF
You can compile this documentation into a formatted PDF directly by executing:
```bash
python generate_doc.py
```
