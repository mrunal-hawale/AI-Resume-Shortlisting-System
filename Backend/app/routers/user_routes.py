<<<<<<< HEAD
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from app.config import MAX_FILE_SIZE_KB, ALLOWED_EXTENSIONS
=======
from fastapi import APIRouter, UploadFile, File, Form
from app.utils.file_validator import validate_resume_file
>>>>>>> 8f72f8f263b3acbd6048300b604a96e39ba4d7ce
from app.schemas.resume_schema import UploadResponse

router = APIRouter(prefix="/user", tags=["User APIs"])

# Temporary in-memory storage until the Database team connects MySQL/PostgreSQL
resumes_db = []

@router.post("/upload-resume", response_model=UploadResponse)
async def upload_resume(
    candidate_name: str = Form(...),
    file: UploadFile = File(...)
):
<<<<<<< HEAD
    # 1. Validate file extension
    if not file.filename.lower().endswith(ALLOWED_EXTENSIONS):
        raise HTTPException(
            status_code=400,
            detail="Invalid file format. Only .pdf or .docx files are allowed."
        )

    # 2. Validate file size in KB
    contents = await file.read()
    file_size_kb = round(len(contents) / 1024, 2)

    if file_size_kb > MAX_FILE_SIZE_KB:
        raise HTTPException(
            status_code=400,
            detail=f"File size ({file_size_kb} KB) exceeds the {MAX_FILE_SIZE_KB} KB limit."
        )

    # Reset file pointer so the AI parser can read it later
    await file.seek(0)

    # 3. Save resume metadata in memory for testing
=======
    # 1. Validate extension and KB size via utils/file_validator.py
    file_size_kb = await validate_resume_file(file)

    # 2. Save resume metadata in memory for testing
>>>>>>> 8f72f8f263b3acbd6048300b604a96e39ba4d7ce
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
<<<<<<< HEAD
    )
=======
    )

>>>>>>> 8f72f8f263b3acbd6048300b604a96e39ba4d7ce
