from fastapi import APIRouter, UploadFile, File, Form
from app.utils.file_validator import validate_resume_file
from app.schemas.resume_schema import UploadResponse

router = APIRouter(prefix="/user", tags=["User APIs"])

# Temporary in-memory storage until the Database team connects MySQL/PostgreSQL
resumes_db = []

@router.post("/upload-resume", response_model=UploadResponse)
async def upload_resume(
    candidate_name: str = Form(...),
    file: UploadFile = File(...)
):
    # 1. Validate extension and KB size via utils/file_validator.py
    file_size_kb = await validate_resume_file(file)

    # 2. Save resume metadata in memory for testing
    resume_record = {
        "resume_id": len(resumes_db) + 1,
        "candidate_name": candidate_name,
        "filename": file.filename,
        "file_size_kb": file_size_kb
    }
    resumes_db.append(resume_record)

    return UploadResponse(
        resume_id=resume_record["resume_id"],
        candidate_name=candidate_name,
        filename=file.filename,
        file_size_kb=file_size_kb,
        message="Resume validated and uploaded successfully!"
    )

