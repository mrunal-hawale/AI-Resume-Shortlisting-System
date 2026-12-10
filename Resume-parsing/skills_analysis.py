# import pandas as pd

# df = pd.read_csv(
#     r"C:\Users\reddy\OneDrive\Documents\GitHub\AI-Resume-Shortlisting-System\Cleaned_AI_Resume_Screening.csv"
# )

# print("CSV file loaded successfully!")
# print(df.head())

   
# print("SKILLS ANALYSIS STARTED!")

# # 2. Display sample skills
# print("\n===== SAMPLE CANDIDATE SKILLS =====")
# print(df["Skills"].head(10).to_string(index=False))

# # 3. Split skills into individual values
# all_skills = (
#     df["Skills"]
#     .dropna()
#     .astype(str)
#     .str.split(r"[,;|]")
#     .explode()
#     .str.strip()
# )

# # 4. Remove empty values
# all_skills = all_skills[all_skills != ""]

# # 5. Count each skill
# skill_counts = all_skills.value_counts()

# print("\n===== ALL SKILLS COUNTS =====")
# print(skill_counts)

# # 6. Display top 10 skills
# top_10_skills = skill_counts.head(10)

# print("\n===== TOP 10 SKILLS =====")
# print(top_10_skills)

# # 7. Visualize top 10 skills
# plt.figure(figsize=(10, 6))

# sns.barplot(
#     x=top_10_skills.values,
#     y=top_10_skills.index
# )

# plt.title("Top 10 Most Common Skills")
# plt.xlabel("Number of Candidates")
# plt.ylabel("Skills")
# plt.tight_layout()
# plt.show()

# print("\nSKILLS ANALYSIS COMPLETED!")

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(
    r"C:\Users\reddy\OneDrive\Documents\GitHub\AI-Resume-Shortlisting-System\Resume-parsing\Cleaned_AI_Resume_Screening.csv"
)

print("SKILLS ANALYSIS STARTED!")
print(df.head())