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
<<<<<<< HEAD
    message: str
=======
    message: str
>>>>>>> 8f72f8f263b3acbd6048300b604a96e39ba4d7ce
