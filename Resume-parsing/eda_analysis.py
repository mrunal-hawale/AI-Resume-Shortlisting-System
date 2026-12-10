
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Read cleaned dataset
df = pd.read_csv("Cleaned_AI_Resume_Screening.csv")

print("EDA Started Successfully!")

# 2. Basic statistics
print("\n===== BASIC STATISTICS =====")
print(df.describe())

# 3. Job role count
print("\n===== JOB ROLE COUNTS =====")
print(df["Job role"].value_counts())

# 4. Education count
print("\n===== EDUCATION COUNTS =====")
print(df["Education"].value_counts())

# 5. Recruiter decision count
print("\n===== RECRUITER DECISION =====")
print(df["Recruiter Decision"].value_counts())

# 6. Average experience
print("\n===== AVERAGE EXPERIENCE =====")
print(df["Experience (Years)"].mean())

# 7. Average salary
print("\n===== AVERAGE SALARY =====")
print(df["Salary Expectation ($)"].mean())

# 8. Average AI score
print("\n===== AVERAGE AI SCORE =====")
print(df["AI Score (0-100)"].mean())

# 9. Job role visualization
plt.figure(figsize=(9, 5))
sns.countplot(data=df, x="Job role")
plt.title("Candidates by Job Role")
plt.xticks(rotation=20)
plt.tight_layout()
plt.show()

# 10. Education visualization
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Education")
plt.title("Candidates by Education")
plt.tight_layout()
plt.show()

# 11. Recruiter decision visualization
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="Recruiter Decision")
plt.title("Recruiter Decision Distribution")
plt.tight_layout()
plt.show()

# 12. Experience distribution
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="Experience (Years)", bins=11)
plt.title("Experience Distribution")
plt.tight_layout()
plt.show()

print("\nEDA COMPLETED!")
