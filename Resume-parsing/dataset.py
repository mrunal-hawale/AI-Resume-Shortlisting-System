# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.metrics import accuracy_score, classification_report

# # 1. Load your CSV file (Replace with your exact CSV filename)
# df = pd.read_csv("C:\\Users\\reddy\\OneDrive\\Documents\\GitHub\\AI-Resume-Shortlisting-System\\AI_Resume_Screening.csv")

# # Clean up any trailing spaces in column names (like 'Job role ')
# df.columns = df.columns.str.strip()

# # 2. Drop columns that shouldn't influence hiring decisions (ID, Name, Salary, pre-existing AI Score)
# X = df.drop(
#     columns=[
#         'Resume_ID',
#         'Salary Expectation ($)',
#         'AI Score (0-100)',
#         'Certifications',
#         'Recruiter Decision'
#     ],
#     errors='ignore'
# )
# # Target variable: Convert 'Hire' -> 1 and 'Reject' -> 0
# y = df['Recruiter Decision'].map({
#     'Hire': 1,
#     'Reject': 0
# })

# # 3. Convert text/categorical columns into numerical features
# # Split comma-separated skills into individual binary columns (One-Hot Encoding)
# skills_dummies = X['Skills'].str.get_dummies(sep=', ')

# # Convert Education, Certifications, and Job role into binary columns
# categorical_dummies = pd.get_dummies(
#     X[['Education', 'Job role']],
#     drop_first=True
# )
# # Combine numerical columns with encoded features
# X_processed = pd.concat([
#     X[['Experience (Years)', 'Projects Count']],
#     skills_dummies,
#     categorical_dummies
# ], axis=1)

# # 4. Split into Training (80%) and Testing (20%) sets
# X_train, X_test, y_train, y_test = train_test_split(X_processed, y, test_size=0.2, random_state=42)

# # 5. Train a Random Forest Classifier
# model = RandomForestClassifier(n_estimators=100, random_state=42)
# model.fit(X_train, y_train)

# # 6. Evaluate Model Performance
# y_pred = model.predict(X_test)
# print(f"Model Accuracy: {accuracy_score(y_test, y_pred) * 100:.2f}%\n")
# print("Classification Report:\n", classification_report(y_test, y_pred, target_names=['Reject', 'Hire']))

# # 7. Predict and Shortlist New Candidates (with probability scores)
# df['Shortlist_Probability (%)'] = (model.predict_proba(X_processed)[:, 1] * 100).round(2)
# df['Predicted_Decision'] = df['Shortlist_Probability (%)'].apply(lambda p: 'Shortlisted' if p >= 50 else 'Rejected')

# # Display Top 10 Shortlisted Candidates
# shortlisted = df[df['Predicted_Decision'] == 'Shortlisted'].sort_values(by='Shortlist_Probability (%)', ascending=False)
# print("\nTop 10 Shortlisted Candidates:")
# print(shortlisted[['Name', 'Job role', 'Experience (Years)', 'Skills', 'Shortlist_Probability (%)']].head(10))

