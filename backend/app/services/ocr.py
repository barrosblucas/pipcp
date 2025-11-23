import fitz  # PyMuPDF

def extract_text_from_pdf(file_path: str) -> str:
    """
    Extracts text from a PDF file using PyMuPDF.
    """
    text = ""
    try:
        with fitz.open(file_path) as doc:
            for page in doc:
                text += page.get_text()
    except Exception as e:
        print(f"Error extracting text from PDF: {e}")
        return ""
    return text

def extract_text_from_file(file_path: str, mime_type: str) -> str:
    if "pdf" in mime_type:
        return extract_text_from_pdf(file_path)
    # Add DOCX support later if needed
    return ""
