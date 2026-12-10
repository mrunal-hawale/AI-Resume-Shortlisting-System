

# process_resume.py

# Import existing Python modules

from resume_processing.parser import parse_resume

from resume_processing.preprocessing import clean_text

from resume_processing.skill_extraction import extract_skills

from vector_db.chroma_setup import store_resume


def process_resume(file_path, candidate_id):
    """
    Complete resume processing pipeline.

    Steps:
    1. Parse resume
    2. Clean extracted text
    3. Extract skills
    4. Generate and store embedding through ChromaDB
    5. Return processed information
    """

    # STEP 1: Resume Parsing

    print("Step 1: Parsing resume...")

    raw_text = parse_resume(file_path)

    if not raw_text or not raw_text.strip():
        raise ValueError("No text extracted from resume.")

    print("Resume parsing completed!")


    # STEP 2: Text Preprocessing

    print("Step 2: Cleaning resume text...")

    cleaned_text = clean_text(raw_text)

    if not cleaned_text:
        raise ValueError("Resume text is empty after preprocessing.")

    print("Text preprocessing completed!")


    # STEP 3: Skill Extraction

    print("Step 3: Extracting skills...")

    skills = extract_skills(cleaned_text)

    print("Skills extracted:", skills)


    # STEP 4: Embedding Generation
    # STEP 5: Store resume in ChromaDB

    print("Step 4: Generating embedding and storing resume...")

    store_resume(
        candidate_id=candidate_id,
        resume_text=cleaned_text,
        skills=skills
    )

    print("Resume successfully stored in ChromaDB!")


    # STEP 6: Return processed information

    result = {

        "candidate_id": candidate_id,

        "raw_text": raw_text,

        "cleaned_text": cleaned_text,

        "skills": skills,

        "message": "Resume processed successfully"

    }

    return result
if __name__ == "__main__":

    resume_path = "uploads/sample_resume.pdf"

    candidate_id = "CAND001"

    try:

        result = process_resume(
            resume_path,
            candidate_id
        )

        print("\n===== FINAL RESULT =====")

        print("Candidate ID:", result["candidate_id"])

        print("Skills:", result["skills"])

        print("Message:", result["message"])

    except Exception as error:

        print("Error:", error)
