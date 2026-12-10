from fastapi import UploadFile, HTTPException
from app.config import MAX_FILE_SIZE_KB, ALLOWED_EXTENSIONS

async def validate_resume_file(file: UploadFile) -> float:
    # 1. Check file extension (.pdf or .docx)
    if not file.filename or not file.filename.lower().endswith(ALLOWED_EXTENSIONS):
        raise HTTPException(
            status_code=400,
            detail="Invalid file format. Only .pdf or .docx files are allowed."
        )

    # 2. Check file size in KB
    contents = await file.read()
    file_size_kb = round(len(contents) / 1024, 2)

    if file_size_kb > MAX_FILE_SIZE_KB:
        raise HTTPException(
            status_code=400,
            detail=f"File size ({file_size_kb} KB) exceeds the {MAX_FILE_SIZE_KB} KB limit."
        )

    # 3. Reset file pointer so downstream functions can read the file
    await file.seek(0)
    return file_size_kb
