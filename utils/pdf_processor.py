from io import BytesIO
from pypdf import PdfReader

class PDFProcessor:
    @staticmethod
    def extract_text_from_pdf(pdf_file) -> str:
        """
        Extracts all text from an uploaded PDF file object.
        """
        try:
            reader = PdfReader(pdf_file)
            text = ""
            for page in reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n"
            return text.strip()
        except Exception as e:
            return f"Error extracting text from PDF: {str(e)}"

    @staticmethod
    def generate_pdf_from_text(text: str) -> bytes:
        """
        Generates a professionally formatted PDF file containing the provided markdown text.
        """
        from fpdf import FPDF

        class ResumePDF(FPDF):
            def header(self):
                pass
            def footer(self):
                self.set_y(-15)
                self.set_font("helvetica", "I", 8)
                self.cell(0, 10, f"Page {self.page_no()}", align="C")

        pdf = ResumePDF()
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.add_page()
        pdf.set_margins(15, 15, 15)
        
        # Clean text from common copy-paste unicode artifacts that fail in latin-1 (e.g., bullet points, smart quotes)
        text = text.replace('\u2013', '-').replace('\u2014', '--')
        text = text.replace('\u2018', "'").replace('\u2019', "'")
        text = text.replace('\u201c', '"').replace('\u201d', '"')
        text = text.replace('\u2022', '-')  # Replace bullet point character
        text = text.replace('\u00a0', ' ')   # Non-breaking space
        
        # Split text into lines
        lines = text.split('\n')
        
        for line in lines:
            line = line.strip()
            if not line:
                pdf.ln(3)
                continue
                
            # Headers
            if line.startswith('# '):
                pdf.ln(4)
                pdf.set_font("helvetica", "B", 18)
                title = line[2:].encode('latin-1', 'replace').decode('latin-1')
                pdf.cell(0, 10, title, new_x="LMARGIN", new_y="NEXT")
                pdf.ln(2)
            elif line.startswith('## '):
                pdf.ln(4)
                pdf.set_font("helvetica", "B", 13)
                section = line[3:].encode('latin-1', 'replace').decode('latin-1')
                pdf.cell(0, 8, section, new_x="LMARGIN", new_y="NEXT")
                # Draw a thin horizontal line under section headers
                pdf.line(pdf.get_x(), pdf.get_y(), pdf.get_x() + 180, pdf.get_y())
                pdf.ln(2)
            elif line.startswith('### '):
                pdf.ln(2)
                pdf.set_font("helvetica", "B", 10.5)
                sub = line[4:].encode('latin-1', 'replace').decode('latin-1')
                pdf.cell(0, 6, sub, new_x="LMARGIN", new_y="NEXT")
            elif line.startswith('- ') or line.startswith('* '):
                pdf.set_font("helvetica", "", 10)
                bullet_text = line[2:].encode('latin-1', 'replace').decode('latin-1')
                bullet_text = bullet_text.replace('**', '') # Clean bold tags in bullet points
                # Bullet character
                pdf.set_x(20) # Indent slightly
                pdf.cell(5, 5, "-", new_x="RIGHT", new_y="TOP")
                pdf.multi_cell(0, 5, bullet_text, new_x="LMARGIN", new_y="NEXT")
            else:
                pdf.set_font("helvetica", "", 10)
                cleaned_line = line.encode('latin-1', 'replace').decode('latin-1')
                cleaned_line = cleaned_line.replace('**', '') # Clean bold tags
                pdf.multi_cell(0, 5, cleaned_line, new_x="LMARGIN", new_y="NEXT")
                
        # Return bytes
        return bytes(pdf.output())
