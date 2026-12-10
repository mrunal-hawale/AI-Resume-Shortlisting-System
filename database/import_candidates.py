
import pandas as pd
from sqlalchemy import text
from app.database import engine

# Step 1: Read the cleaned CSV file
df = pd.read_csv(
    "raw/candidates.csv",
    dtype={"Resume_ID": "string"}
)

# Step 2: Map CSV column names to PostgreSQL column names
df = df.rename(columns={
    "Resume_ID": "resume_id",
    "Name": "name",
    "Skills": "skills",
    "Experience (Years)": "experience_years",
    "Education": "education",
    "Certifications": "certifications",
    "Job role": "job_role",
    "Recruiter Decision": "recruiter_decision",
    "Salary Expectation ($)": "salary_expectation",
    "Projects Count": "projects_count",
    "AI Score (0-100)": "ai_score"
})

# Step 3: Convert numeric columns
numeric_columns = [
    "experience_years",
    "salary_expectation",
    "projects_count",
    "ai_score"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Step 4: Replace missing values with None
df = df.astype(object).where(pd.notna(df), None)

# Step 5: Prepare SQL INSERT query
insert_query = text("""
    INSERT INTO candidates (
        resume_id,
        name,
        skills,
        experience_years,
        education,
        certifications,
        job_role,
        recruiter_decision,
        salary_expectation,
        projects_count,
        ai_score
    )
    VALUES (
        :resume_id,
        :name,
        :skills,
        :experience_years,
        :education,
        :certifications,
        :job_role,
        :recruiter_decision,
        :salary_expectation,
        :projects_count,
        :ai_score
    )
""")

# Step 6: Insert records into PostgreSQL
records = df.to_dict(orient="records")

try:
    with engine.begin() as connection:
        connection.execute(insert_query, records)

    print("CSV data imported successfully!")
    print(f"Total records imported: {len(records)}")

except Exception as e:
    print("Data import failed!")
    print(e)
