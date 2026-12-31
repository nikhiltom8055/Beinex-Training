"""
document_helper.py
Handles PDF and TXT file validation, text extraction, context-limit trimming,
and building the grounded system prompt so the LLM answers from the document.
"""

from pypdf import PdfReader  # Used to open and extract text from PDF files


MAX_FILE_SIZE = 5 * 1024 * 1024   # Maximum upload size: 5 MB
MAX_DOC_CHARS = 12000             # Keep text within a safe LLM context window limit
ALLOWED_EXTENSIONS = (".pdf", ".txt")


def extract_document_text(uploaded_file):
    """
    Validate an uploaded PDF or TXT file and extract its text.
    Returns (doc_info_dict, None) on success, or (None, error_message) on error.
    """
    if uploaded_file is None:
        return None, "No file uploaded."

    file_name = uploaded_file.name
    file_size = uploaded_file.size

    # 1. Check extension (.pdf or .txt only)
    if not file_name.lower().endswith(ALLOWED_EXTENSIONS):
        return None, "Unsupported file format. Please upload a PDF or TXT file."

    # 2. Check for empty file (0 bytes)
    if file_size == 0:
        return None, "The uploaded file is empty (0 bytes)."

    # 3. Check file size limit (5 MB)
    if file_size > MAX_FILE_SIZE:
        return None, "File is too large. Maximum allowed size is 5 MB."

    extracted_text = ""
    page_count = 1

    try:
        # Reset file pointer to the start before reading (important on Streamlit reruns)
        uploaded_file.seek(0)

        if file_name.lower().endswith(".txt"):
            # Read bytes and decode as UTF-8 text
            raw_bytes = uploaded_file.read()
            extracted_text = raw_bytes.decode("utf-8")

        else:
            # Read PDF pages using pypdf
            reader = PdfReader(uploaded_file)

            if reader.is_encrypted:
                return None, "This PDF is password-protected and cannot be read."

            page_count = len(reader.pages)
            page_texts = []
            for page in reader.pages:
                text_on_page = page.extract_text() or ""
                if text_on_page.strip():
                    page_texts.append(text_on_page.strip())

            extracted_text = "\n\n".join(page_texts)

    except UnicodeDecodeError:
        return None, "Could not read this TXT file. Please make sure it uses UTF-8 encoding."
    except Exception as err:
        return None, f"Could not read the uploaded document: {err}"

    # 4. Make sure the file actually contains readable text
    cleaned_text = extracted_text.strip()
    if not cleaned_text:
        return None, (
            "No readable text was found in this file. "
            "If it is a scanned PDF image, OCR is required."
        )

    # 5. Trim very long documents to stay within Groq context limits
    was_trimmed = False
    if len(cleaned_text) > MAX_DOC_CHARS:
        cleaned_text = cleaned_text[:MAX_DOC_CHARS]
        was_trimmed = True

    doc_info = {
        "name": file_name,
        "size": file_size,
        "pages": page_count,
        "words": len(cleaned_text.split()),
        "text": cleaned_text,
        "was_trimmed": was_trimmed,
    }
    return doc_info, None


def build_document_system_prompt(user_system_prompt, doc_info):
    """
    Build the system instruction telling the LLM to answer only from the uploaded
    document and state clearly when requested information is unavailable.
    """
    parts = []

    if user_system_prompt.strip():
        parts.append(user_system_prompt.strip())

    parts.append(
        "Answer the user's request strictly based on the uploaded document below.\n"
        "- For summarization, summarize only the points present in the document.\n"
        "- If the requested information is not present in the document, clearly say: "
        "'This information is not available in the uploaded document.' Do not guess.\n\n"
        f"Document Name: {doc_info['name']}\n"
        f"Document Content:\n{doc_info['text']}"
    )

    return "\n\n".join(parts)
