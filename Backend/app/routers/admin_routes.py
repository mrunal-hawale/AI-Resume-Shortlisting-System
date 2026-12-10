from fastapi import APIRouter, HTTPException
from typing import List
from app.schemas.job_schema import JobCreate, JobResponse
from app.schemas.resume_schema import ShortlistResult
from app.routers.user_routes import resumes_db

router = APIRouter(prefix="/admin", tags=["Admin APIs"])

# Temporary in-memory storage until the Database team connects MySQL/PostgreSQL
jobs_db = []

@router.post("/requirements", response_model=JobResponse)
def add_job_requirement(job: JobCreate):
    new_job = {
        "job_id": len(jobs_db) + 1,
        "title": job.title,
        "required_skills": job.required_skills,
        "description": job.description
    }
    jobs_db.append(new_job)

    return JobResponse(
        job_id=new_job["job_id"],
        title=new_job["title"],
        required_skills=new_job["required_skills"],
        message="Job requirement added successfully!"
    )

@router.get("/shortlist/{job_id}", response_model=List[ShortlistResult])
def get_shortlisted_candidates(job_id: int):
    # Check if the requested job exists
    job = next((item for item in jobs_db if item["job_id"] == job_id), None)
    if not job:
        raise HTTPException(status_code=404, detail="Job ID not found. Create a job first.")

    if not resumes_db:
        raise HTTPException(status_code=404, detail="No resumes uploaded yet.")

    # Placeholder scoring logic (will be replaced by the AI team's vector + fuzzy matcher)
    results = []
    for res in resumes_db:
        score = 82.5 if res["resume_id"] % 2 == 1 else 45.0
        status = "Y" if score >= 60.0 else "N"

        results.append(
            ShortlistResult(
                resume_id=res["resume_id"],
                candidate_name=res["candidate_name"],
                filename=res["filename"],
                status=status,
                match_score=score
            )
        )

<<<<<<< HEAD
    return results
=======
    return results
>>>>>>> 8f72f8f263b3acbd6048300b604a96e39ba4d7ce
