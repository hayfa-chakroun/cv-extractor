from fastapi import FastAPI, UploadFile, File, HTTPException
from services.pdf_parser import extract_text_from_pdf
from services.docx_parser import extract_text_from_docx
from services.extractor import (
    clean_text,
    extract_email,
    extract_phone,
    extract_degree,
    extract_name
)
from models.cv_result import CVResult

app = FastAPI(title="CV Extractor API")

@app.post("/api/v1/upload-cv", response_model=CVResult)
async def upload_cv(file: UploadFile = File(...)):

    if not file.filename.lower().endswith((".pdf", ".docx")):
        raise HTTPException(status_code=400, detail="Format non supporté")

    try:
        if file.filename.lower().endswith(".pdf"):
            raw_text = extract_text_from_pdf(file.file)
        else:
            raw_text = extract_text_from_docx(file.file)

        text = clean_text(raw_text)
        first_name, last_name = extract_name(raw_text)
        return CVResult(
                first_name=first_name,
                last_name=last_name,
                email=extract_email(text),
                phone=extract_phone(text),
                degree=extract_degree(text),
)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
