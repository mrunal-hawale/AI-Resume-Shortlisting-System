import re


# Step 1: Create a predefined skill dictionary
SKILL_DICTIONARY = {

    "Programming Languages": [
        "python",
        "java",
        "c++",
        "c#",
        "javascript"
    ],

    "Database": [
        "sql",
        "mysql",
        "postgresql",
        "mongodb"
    ],

    "Data Analysis": [
        "pandas",
        "numpy",
        "excel",
        "power bi",
        "tableau"
    ],

    "Machine Learning": [
        "machine learning",
        "deep learning",
        "scikit-learn",
        "tensorflow",
        "pytorch"
    ],

    "Web Development": [
        "fastapi",
        "flask",
        "django",
        "react"
    ],

    "Other Technical Skills": [
        "nlp",
        "computer vision",
        "opencv",
        "git",
        "github"
    ]
}


# Step 2: Extract skills from resume text
def extract_skills(cleaned_text):

    extracted_skills = []

    # Step 3: Check each skill category
    for category, skills in SKILL_DICTIONARY.items():

        # Step 4: Check each skill
        for skill in skills:

            # Match the complete skill phrase
            # Avoid matching a skill inside a larger word
            pattern = (
                r"(?<![a-z0-9+#])"
                + re.escape(skill)
                + r"(?![a-z0-9+#])"
            )

            if re.search(pattern, cleaned_text):

                extracted_skills.append(skill)

    return extracted_skills


# Step 5: Test the function
resume_text = """
I have experience in Python, SQL, Pandas,
NumPy, Machine Learning, FastAPI and React.
"""

# Convert the text to lowercase before searching
cleaned_text = resume_text.lower()

skills_found = extract_skills(cleaned_text)

print("Extracted Skills:")
print(skills_found)