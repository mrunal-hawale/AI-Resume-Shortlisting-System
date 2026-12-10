<<<<<<< HEAD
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
=======
import os
from fastapi import UploadFile, HTTPException
from app.config import MAX_FILE_SIZE_KB, ALLOWED_EXTENSIONS


async def validate_resume_file(file: UploadFile) -> float:
    """
    Validates an uploaded resume file for:
    1. Presence of a valid filename and allowed extension (.pdf or .docx)
    2. Non-empty file content (greater than 0 KB)
    3. File size within MAX_FILE_SIZE_KB defined in config.py

    Resets the file stream cursor to byte 0 and returns the file size in KB.
    """
    # 1. Check that a file was actually attached and has a filename
    if not file or not file.filename:
        raise HTTPException(
            status_code=400,
            detail="No file uploaded. Please attach a .pdf or .docx resume."
        )

    # 2. Extract and validate the file extension (case-insensitive)
    _, file_extension = os.path.splitext(file.filename.lower())
    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid file format '{file_extension}'. Only {', '.join(ALLOWED_EXTENSIONS)} files are allowed."
        )

    # 3. Read file bytes into memory to measure exact size
    contents = await file.read()
    file_size_bytes = len(contents)

    # 4. Reject empty (0-byte) files before they reach the AI text parser
    if file_size_bytes == 0:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty (0 KB). Please upload a valid resume."
        )

    # 5. Convert bytes to KB and enforce the maximum KB limit
    file_size_kb = round(file_size_bytes / 1024, 2)
    if file_size_kb > MAX_FILE_SIZE_KB:
        raise HTTPException(
            status_code=400,
            detail=f"File size ({file_size_kb} KB) exceeds the maximum allowed limit of {MAX_FILE_SIZE_KB} KB."
        )

    # 6. Rewind the file pointer back to the start so downstream parsers can read it
    await file.seek(0)

    return file_size_kb
>>>>>>> 8f72f8f263b3acbd6048300b604a96e39ba4d7ce
