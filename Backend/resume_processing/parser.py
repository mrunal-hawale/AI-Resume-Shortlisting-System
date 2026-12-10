
from pathlib import Path

import fitz  # PyMuPDF
from docx import Document


# Maximum file size: 10 MB
MAX_FILE_SIZE = 10 * 1024 * 1024


def extract_text_from_pdf(file_path):
    """
    Extract text from all pages of a PDF file.
    """

    extracted_pages = []

    try:
        # Open the PDF
        pdf_document = fitz.open(file_path)

        # Check whether the PDF is password protected
        if pdf_document.needs_pass:
            pdf_document.close()
            raise ValueError("Password-protected PDF is not supported.")

        # Check every page
        for page_number, page in enumerate(pdf_document, start=1):

            # Extract text from the current page
            page_text = page.get_text("text")

            # Add page number and extracted text
            extracted_pages.append(
                f"\n--- Page {page_number} ---\n{page_text}"
            )

        pdf_document.close()

        # Combine all pages into one string
        return "\n".join(extracted_pages)

    except Exception as error:
        raise ValueError(f"Error reading PDF: {error}") from error


def extract_text_from_docx(file_path):
    """
    Extract text from paragraphs and tables in a DOCX file.
    """

    try:
        # Open the Word document
        document = Document(file_path)

        extracted_content = []

        # Extract paragraphs
        for paragraph in document.paragraphs:

            text = paragraph.text.strip()

            if text:
                extracted_content.append(text)

        # Extract text from tables
        for table in document.tables:

            for row in table.rows:

                row_text = []

                for cell in row.cells:
                    cell_text = cell.text.strip()

                    if cell_text:
                        row_text.append(cell_text)

                if row_text:
                    extracted_content.append(
                        " | ".join(row_text)
                    )

        # Combine all extracted content
        return "\n".join(extracted_content)

    except Exception as error:
        raise ValueError(f"Error reading DOCX: {error}") from error


def parse_resume(file_path):
    """
    Main function to parse PDF or DOCX resumes.
    """

    file_path = Path(file_path)

    # Check whether the file exists
    if not file_path.exists():
        raise FileNotFoundError(
            f"Resume file not found: {file_path}"
        )

    # Check whether the path points to a file
    if not file_path.is_file():
        raise ValueError("The provided path is not a file.")

    # Check file size
    if file_path.stat().st_size > MAX_FILE_SIZE:
        raise ValueError("Resume file is larger than 10 MB.")

    # Check file extension
    extension = file_path.suffix.lower()

    if extension == ".pdf":

        extracted_text = extract_text_from_pdf(file_path)

    elif extension == ".docx":

        extracted_text = extract_text_from_docx(file_path)

    else:

        raise ValueError(
            "Unsupported file format. Upload PDF or DOCX."
        )

    # Check whether any text was extracted
    if not extracted_text.strip():
        raise ValueError(
            "No text found. The resume may be scanned or image-based."
        )

    # Return extracted text
    return extracted_text


# Test the parser
if __name__ == "__main__":

    resume_path = r"C:\Users\Snehal Dhumal\OneDrive\Documents\GitHub\AI-Resume-Shortlisting-System\PDF\001_Ashley_Ali.pdf"
    try:

        resume_text = parse_resume(resume_path)

        print("PDF parsing successfully!")

        print("\nExtracted Resume Text:\n")

        print(resume_text)

    except (FileNotFoundError, ValueError) as error:

        print("PDF parsing failed:", error)
