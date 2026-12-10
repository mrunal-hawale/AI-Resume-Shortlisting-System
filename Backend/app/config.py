<<<<<<< HEAD
MAX_FILE_SIZE_KB = 500
ALLOWED_EXTENSIONS = (".pdf", ".docx")
PROJECT_NAME = "AI Resume Shortlisting System"
=======
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
MAX_FILE_SIZE_KB = int(os.getenv("MAX_FILE_SIZE_KB", 500))
ALLOWED_EXTENSIONS = (".pdf", ".docx")
>>>>>>> 8f72f8f263b3acbd6048300b604a96e39ba4d7ce
