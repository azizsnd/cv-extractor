from fastapi import FastAPI, UploadFile, File, HTTPException
from services.pdf_parser import extract_text_from_pdf
from services.docx_parser import extract_text_from_docx
from services.extractor import extract_cv_data
from models.cv_result import CVResult
import uvicorn
import io

app = FastAPI(title="CV Extractor API")

@app.post("/api/v1/upload-cv", response_model=CVResult)
async def upload_cv(file: UploadFile = File(...)):
    filename = file.filename.lower()
    
    text = ""
    
    if filename.endswith(".pdf"):
        text = extract_text_from_pdf(file.file)
        
    elif filename.endswith(".docx"):
        text = await extract_text_from_docx(file)
        
    else:
        raise HTTPException(status_code=400, detail="Invalid file format. Only PDF and DOCX are supported.")
        
    if not text:
        raise HTTPException(status_code=400, detail="Could not extract text from file.")
        
    data = extract_cv_data(text)
    
    return CVResult(**data)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
