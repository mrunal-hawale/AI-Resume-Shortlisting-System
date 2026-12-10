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
<<<<<<< HEAD
    match_score: float
=======
    match_score: float
>>>>>>> 8f72f8f263b3acbd6048300b604a96e39ba4d7ce
