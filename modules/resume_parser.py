import os
from PyPDF2 import PdfReader
import docx


def parse_resume(file_path):
    """
    Extract raw text from PDF, DOCX, or TXT resume
    """
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return _parse_pdf(file_path)
    elif ext == ".docx":
        return _parse_docx(file_path)
    elif ext == ".txt":
        return _parse_txt(file_path)
    else:
        raise ValueError("Unsupported file format")


def _parse_pdf(path):
    text = ""
    reader = PdfReader(path)
    for page in reader.pages:
        text += page.extract_text() or ""
    return text


def _parse_docx(path):
    doc = docx.Document(path)
    return "\n".join([p.text for p in doc.paragraphs])


def _parse_txt(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()
