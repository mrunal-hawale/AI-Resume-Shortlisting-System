import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# ==========================================
# STEP 1: LOAD DATASET
# ==========================================

df = pd.read_csv(
    r"C:\Users\USER\Documents\GitHub\AI-Resume-Shortlisting-System\Resume-parsing\Cleaned_AI_Resume_Screening.csv"
)

print("Dataset loaded successfully!")

# ==========================================
# STEP 2: CLEAN COLUMN NAMES
# ==========================================

df.columns = df.columns.str.strip()

print("\n===== DATASET SHAPE =====")
print(df.shape)

print("\n===== DATASET COLUMNS =====")
print(df.columns.tolist())

# ==========================================
# STEP 3: CHECK MISSING VALUES
# ==========================================

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== DUPLICATE ROWS =====")
print(df.duplicated().sum())

# ==========================================
# STEP 4: REMOVE DUPLICATES
# ==========================================

df = df.drop_duplicates()

# ==========================================
# STEP 5: IDENTIFY TARGET COLUMN
# ==========================================

possible_targets = [
    "Shortlisted",
    "Recruiter Decision",
    "Recruiter Decision ",
    "Hiring Decision",
    "Selection Status",
    "Status",
    "Label"
]

target_column = next(
    (col for col in possible_targets if col in df.columns),
    None
)

if target_column is None:

    print("\nERROR: Target column not found!")

    print("Available columns:")
    print(df.columns.tolist())

    raise ValueError(
        "Please identify the actual target column in your CSV."
    )

print("\nTarget column selected:", target_column)

# ==========================================
# STEP 6: REMOVE ROWS WITH MISSING TARGET
# ==========================================

df = df.dropna(subset=[target_column])

# ==========================================
# STEP 7: SEPARATE X AND Y
# ==========================================

X = df.drop(columns=[target_column])
y = df[target_column]

print("\n===== INPUT FEATURES =====")
print(X.head())

print("\n===== TARGET VARIABLE =====")
print(y.head())

# ==========================================
# STEP 8: REMOVE IDENTIFIER COLUMNS
# ==========================================

identifier_columns = [
    col for col in X.columns
    if col.lower() in ["id", "candidate id", "resume id"]
]

X = X.drop(columns=identifier_columns)

# ==========================================
# STEP 9: HANDLE MISSING VALUES
# ==========================================

for col in X.columns:

    if pd.api.types.is_numeric_dtype(X[col]):

        X[col] = X[col].fillna(X[col].median())

    else:

        X[col] = X[col].fillna("Unknown")

# ==========================================
# STEP 10: ENCODE CATEGORICAL FEATURES
# ==========================================

X = pd.get_dummies(X, drop_first=True)

print("\n===== ENCODED FEATURES =====")
print(X.head())

# ==========================================
# STEP 11: ENCODE TARGET VARIABLE
# ==========================================

label_encoder = LabelEncoder()

y = label_encoder.fit_transform(y.astype(str))

print("\nTarget classes:")
print(label_encoder.classes_)

# ==========================================
# STEP 12: SPLIT DATASET
# ==========================================

if len(X) < 2:
    raise ValueError("Not enough rows to train and test the model.")

class_counts = pd.Series(y).value_counts()

stratify_data = (
    y if class_counts.min() >= 2 else None
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=stratify_data
)

print("\nTraining data shape:", X_train.shape)
print("Testing data shape:", X_test.shape)

# ==========================================
# STEP 13: TRAIN RANDOM FOREST MODEL
# ==========================================

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

print("\nRandom Forest Model trained successfully!")

# ==========================================
# STEP 14: MAKE PREDICTIONS
# ==========================================

y_pred = model.predict(X_test)

# ==========================================
# STEP 15: EVALUATE MODEL
# ==========================================

accuracy = accuracy_score(y_test, y_pred)

print("\n===== MODEL ACCURACY =====")
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\n===== CLASSIFICATION REPORT =====")

print(
    classification_report(
        y_test,
        y_pred,
        labels=np.arange(len(label_encoder.classes_)),
        target_names=label_encoder.classes_,
        zero_division=0
    )
)

print("\n===== CONFUSION MATRIX =====")
print(confusion_matrix(y_test, y_pred))

# ==========================================
# STEP 16: FEATURE IMPORTANCE
# ==========================================

importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\n===== TOP 10 IMPORTANT FEATURES =====")
print(importance.head(10).to_string(index=False))

print("\n===== MODEL TRAINING COMPLETED =====")