import pdfplumber
from fastapi import UploadFile, HTTPException

def extract_text_from_pdf(file_obj) -> str:
    """
    Extract text from a PDF file using pdfplumber.
    accepts a file-like object.
    """
    try:
        text = ""
        with pdfplumber.open(file_obj) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error parsing PDF: {str(e)}")
