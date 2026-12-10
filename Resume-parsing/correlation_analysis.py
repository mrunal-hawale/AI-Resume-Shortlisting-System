
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Read cleaned dataset
df = pd.read_csv("Cleaned_AI_Resume_Screening.csv")

print("CORRELATION ANALYSIS STARTED!")

# 2. Select numerical columns
numeric_df = df[
    [
        "Experience (Years)",
        "Salary Expectation ($)",
        "Projects Count",
        "AI Score (0-100)"
    ]
]

# 3. Calculate correlation
correlation = numeric_df.corr()

print("\n===== CORRELATION MATRIX =====")
print(correlation)

# 4. Create heatmap
plt.figure(figsize=(9, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

print("\nCORRELATION ANALYSIS COMPLETED!")
