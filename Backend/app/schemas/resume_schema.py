from pydantic import BaseModel

class UploadResponse(BaseModel):
    resume_id: int
    candidate_name: str
    filename: str
    file_size_kb: float
    message: str

class ShortlistResult(BaseModel):
    resume_id: int
    candidate_name: str
    filename: str
    status: str        # "Y" (Valid / Shortlisted) or "N" (Invalid / Rejected)
    match_score: float
