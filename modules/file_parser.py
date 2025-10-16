import pdfplumber
import pandas as pd
from docx import Document
import os

def extract_text(file_path: str) -> str:
    ext = os.path.splitext(file_path)[1].lower()
    if ext == ".pdf":
        return extract_pdf(file_path)
    elif ext == ".docx":
        return extract_docx(file_path)
    elif ext == ".xlsx":
        return extract_xlsx(file_path)
    else:
        raise ValueError("Unsupported file format.")

def extract_pdf(path):
    text = ""
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text.strip()

def extract_docx(path):
    doc = Document(path)
    return "\n".join([p.text for p in doc.paragraphs])

def extract_xlsx(path):
    dfs = pd.read_excel(path, sheet_name=None)
    text = ""
    for name, df in dfs.items():
        text += f"\n--- Sheet: {name} ---\n"
        text += df.to_string(index=False)
    return text
