import docx
from fastapi import UploadFile, HTTPException
import io

async def extract_text_from_docx(file: UploadFile) -> str:
    try:
        content = await file.read()
        await file.seek(0)
        
        doc = docx.Document(io.BytesIO(content))
        text = "\n".join([para.text for para in doc.paragraphs])
        return text
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error parsing DOCX: {str(e)}")
