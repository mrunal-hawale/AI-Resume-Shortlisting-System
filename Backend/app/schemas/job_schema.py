from pydantic import BaseModel
from typing import List

class JobCreate(BaseModel):
    title: str
    required_skills: List[str]
    description: str

class JobResponse(BaseModel):
    job_id: int
    title: str
    required_skills: List[str]
    message: str
