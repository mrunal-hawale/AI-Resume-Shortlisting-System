
import chromadb

from backend.embeddings.embedding_model import generate_embedding


# Step 1: Create a persistent ChromaDB client
client = chromadb.PersistentClient(
    path="./chroma_db"
)


# Step 2: Create or access a collection
collection = client.get_or_create_collection(
    name="resume_collection",
    metadata={"hnsw:space": "cosine"}
)


# Step 3: Function to store a candidate resume
def store_resume(candidate_id, resume_text, skills):

    # Generate embedding for the resume
    embedding = generate_embedding(resume_text)

    # Store resume in ChromaDB
    collection.upsert(
        ids=[str(candidate_id)],

        embeddings=[embedding],

        documents=[resume_text],

        metadatas=[{
            "candidate_id": str(candidate_id),
            "skills": ", ".join(skills)
        }]
    )

    print("Resume stored successfully!")


# Step 4: Function to search similar resumes
def search_resumes(job_description, number_of_results=5):

    # Generate embedding for job description
    job_embedding = generate_embedding(job_description)

    # Search ChromaDB
    results = collection.query(
        query_embeddings=[job_embedding],
        n_results=number_of_results
    )

    return results


# Step 5: Test the database
if __name__ == "__main__":

    resume = """
    Python developer with experience in SQL,
    Pandas, NumPy, Machine Learning and FastAPI.
    """

    candidate_skills = [
        "python",
        "sql",
        "pandas",
        "numpy",
        "machine learning",
        "fastapi"
    ]

    store_resume(
        candidate_id="candidate_101",
        resume_text=resume,
        skills=candidate_skills
    )

    job_description = """
    We need a Python developer with SQL,
    Pandas and Machine Learning experience.
    """

    results = search_resumes(job_description)

    print("\nSimilar Resume Results:")

    for i, resume_text in enumerate(results["documents"][0]):

        print("\nResume:", resume_text)

        print("Metadata:", results["metadatas"][0][i])

        print("Distance:", results["distances"][0][i])
