import fitz  # PyMuPDF
import docx

def extract_text_from_pdf(file_path: str) -> str:
    """Extracts text from a given PDF file path."""
    text = ""
    try:
        doc = fitz.open(file_path)
        for page in doc:
            text += page.get_text()
        return text
    except Exception as e:
        print(f"Error parsing PDF: {e}")
        return ""

def extract_text_from_docx(file_path: str) -> str:
    """Extracts text from a given DOCX file path."""
    text = ""
    try:
        doc = docx.Document(file_path)
        for para in doc.paragraphs:
            text += para.text + "\n"
        return text
    except Exception as e:
        print(f"Error parsing DOCX: {e}")
        return ""

def extract_text(file_path: str, filename: str) -> str:
    """Detects file type and extracts text."""
    if filename.lower().endswith(".pdf"):
        return extract_text_from_pdf(file_path)
    elif filename.lower().endswith((".doc", ".docx")):
        return extract_text_from_docx(file_path)
    else:
        return ""
