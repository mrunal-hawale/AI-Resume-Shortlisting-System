import re
def clean_text(text):
    
    text= text.lower()
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^a-z0-9\s+#.]', '', text)
    
    text= text.strip() #remove spaces from start and end
    
    return text

resume_text = " sample resume text! It includes various details about the candidate's experience, skills, and education.  "
cleaned_resume_text = clean_text(resume_text)

print("Original Resume Text:")
print(resume_text)
print("\nCleaned Resume Text:")
print(cleaned_resume_text)