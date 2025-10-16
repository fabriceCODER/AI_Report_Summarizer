from docx import Document

def export_to_docx(summary_text: str, output_path: str):
    doc = Document()
    doc.add_heading("AI Business Report Summary", level=1)
    doc.add_paragraph(summary_text)
    doc.save(output_path)
