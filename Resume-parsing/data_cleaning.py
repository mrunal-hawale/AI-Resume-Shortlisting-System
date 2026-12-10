
import pandas as pd

# 1. Read CSV
df = pd.read_csv("AI_Resume_Screening.csv")

df.columns = df.columns.str.strip()

print("CSV loaded successfully!")

# 2. First 100 students
print("\nFIRST 100 STUDENTS")
print(df.head(100).to_string(index=False))

# 3. Missing values before cleaning
print("\nMISSING VALUES BEFORE CLEANING")
print(df.isnull().sum())

# 4. Replace missing certifications
df["Certifications"] = df["Certifications"].fillna("Not Provided")

# 5. Check missing values after cleaning
print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

# 6. Find repeated names
print("\nREPEATED NAMES")
repeated_names = df[df.duplicated(
    subset=["Name"], keep=False
)]

print(repeated_names[["Resume_ID", "Name"]].sort_values("Name"))

# 7. Count unique values
print("\nUNIQUE VALUE COUNTS")
print(df.nunique())

# 8. DATA VALIDATION

print("\n===== DATA VALIDATION =====")

# 1. Check negative experience
print("\nNegative Experience:")
print(df[df["Experience (Years)"] < 0])

# 2. Check negative projects
print("\nNegative Projects:")
print(df[df["Projects Count"] < 0])

# 3. Check invalid AI scores
print("\nInvalid AI Scores:")
print(df[
    (df["AI Score (0-100)"] < 0) |
    (df["AI Score (0-100)"] > 100)
])

# 4. Check negative salary
print("\nNegative Salary:")
print(df[df["Salary Expectation ($)"] < 0])

# 5. Check Recruiter Decision values
print("\nRecruiter Decision:")
print(df["Recruiter Decision"].value_counts())

# 6. Check data types
print("\nDATA TYPES:")
print(df.dtypes)

print("\n===== VALIDATION COMPLETED =====")

# 8. Save cleaned CSV
df.to_csv("Cleaned_AI_Resume_Screening.csv", index=False)

print("\nCLEANING COMPLETED!")
print("Total students:", len(df))
print("Cleaned file saved successfully!")
