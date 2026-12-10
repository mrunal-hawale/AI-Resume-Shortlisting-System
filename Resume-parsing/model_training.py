import pandas as pd
import numpy as np

# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import LabelEncoder, StandardScaler
# from sklearn.ensemble import RandomForestClassifier

# from sklearn.metrics import (
#     accuracy_score,
#     classification_report,
#     confusion_matrix
# )

# print("Libraries imported successfully!")

# load the dataset
df = pd.read_csv(
    r"C:\Users\reddy\OneDrive\Documents\GitHub\AI-Resume-Shortlisting-System\Resume-parsing\Cleaned_AI_Resume_Screening.csv"
)

# print("Dataset loaded successfully!")

# print(df.head())

# print("\nDataset Shape:")
# print(df.shape)

# print("\nDataset Columns:")
# print(df.columns.tolist())

#check for missing values
print("\n===== MISSING VALUES =====")

print(df.isnull().sum())

print("\n===== DUPLICATE VALUES =====")

print(df.duplicated().sum())

print(df.columns.tolist())

# Step 6. Check your target column
print("\n===== AVAILABLE COLUMNS =====")

for column in df.columns:
    print(column)

# Step 7. Prepare input and output data
print("\n===== ACTUAL DATASET COLUMNS =====")

print(df.columns.tolist())

print("\n===== FIRST 5 ROWS =====")

print(df.head().to_string())




print("Input features:")
print(X.head())

print("\nTarget values:")
print(y.head())