import os
from dotenv import load_dotenv

load_dotenv()

PROJECT_NAME = "AI Resume Shortlisting System"
MAX_FILE_SIZE_KB = int(os.getenv("MAX_FILE_SIZE_KB", 500))
ALLOWED_EXTENSIONS = (".pdf", ".docx")
DATABASE_URL = os.getenv("DATABASE_URL")
