# My AI Chatbot – Document Upload & Analysis (PDF / TXT)

A simple, beginner-friendly **Streamlit + Groq** chatbot (`openai/gpt-oss-20b`) enhanced with **PDF and TXT document upload, text extraction, summarization, and document-grounded Q&A**, while keeping all earlier features working (Function Calling, Normal Chat, Structured JSON with Pydantic, and Resume Extraction).

Each feature stays in its own small file and is called from `main.py` when needed.

---

## Project Structure

```text
Afternoon/
├── main.py                # Main Streamlit UI connecting all modules
├── config.py              # Loads .env and stores presets, modes & quick prompts
├── document_helper.py     # PDF/TXT validation, pypdf extraction & grounded Q&A prompts
├── tool_runner.py         # Runs Calculator & Weather tools requested by Groq
├── calculator_tool.py     # Calculator function + JSON schema
├── weather_tool.py        # Open-Meteo weather lookup + JSON schema
├── structured_helper.py   # Pydantic models & JSON validation helpers
├── ui_helper.py           # Displays chat messages, tool details & JSON blocks
├── samples/               # Sample TXT & PDF files for testing
│   ├── company_leave_policy.txt
│   └── ai_internship_overview.pdf
├── .env                   # API key & Open-Meteo URLs (ignored by Git)
├── .gitignore             # Excludes .env, __pycache__/, and .venv/
├── requirements.txt       # streamlit, groq, python-dotenv, pydantic, requests, pypdf
├── README.md              # Documentation, sample test logs, observations & screenshots
└── Results/               # App screenshots
```

---

## How to Run

1. Open PowerShell anywhere and run:
   ```powershell
   C:\Users\nikhi\OneDrive\Desktop\Beinex1\.venv\Scripts\python.exe -m streamlit run C:\Users\nikhi\OneDrive\Desktop\Beinex1\Beinex-Training\31-12-2026\Afternoon\main.py
   ```

---

## App Overview

The chatbot starts in **Document Analysis (PDF / TXT)** mode with sidebar settings for Response Mode, System Prompt Presets, Temperature (`0.0`–`1.5`), and a PDF/TXT upload box.

![Chatbot Interface in Document Analysis Mode](Results/Screenshot%202026-12-31%20150507.png)

---

## Sample Documents, Prompts, Responses & Screenshots

### 1. TXT Document – `samples/company_leave_policy.txt`

#### Upload & Extracted Text Preview

Shows `company_leave_policy.txt` loaded (`1 page(s), 99 words`) along with the expanded **View Extracted Document Content** panel.

![TXT File Loaded](Results/Screenshot%202026-12-31%20150522.png)

![TXT Extracted Content Preview](Results/Screenshot%202026-12-31%20150531.png)

#### Document Summarization

- **Prompt:** `Summarize the uploaded document clearly in simple bullet points.`
- **LLM Response:** Summarized office hours (9:30 AM – 6:00 PM IST), core hours, 18 days annual leave, 10 days sick leave, 3-day advance leave rule, up to 2 remote days/week, and HR email.

![TXT Summarization Response](Results/Screenshot%202026-12-31%20150540.png)

#### Document Q&A & Unavailable Information Check

- **Prompt 1 (Answer in document):** `How many paid annual leave days do employees get?`
- **LLM Response 1:** `Employees receive 18 days of paid annual leave per year.`

![TXT Document Question Answered](Results/Screenshot%202026-12-31%20150600.png)

- **Prompt 2 (Not in document):** `What is the CEO's phone number and office zip code in this document?`
- **LLM Response 2:** `This information is not available in the uploaded document.`

![TXT Unavailable Information Response](Results/Screenshot%202026-12-31%20150628.png)

---

### 2. PDF Document – `samples/ai_internship_overview.pdf`

#### Upload & Extracted PDF Text

Shows `ai_internship_overview.pdf` loaded (`1 page(s), 62 words`) and text extracted cleanly with `pypdf`.

![PDF File Loaded](Results/Screenshot%202026-12-31%20150658.png)

![PDF Extracted Content Preview](Results/Screenshot%202026-12-31%20150715.png)

#### PDF Summarization & Key Facts Extraction

- **Prompt 1 (Summary):** `Summarize the uploaded document clearly in simple bullet points.`
- **Prompt 2 (Facts):** `List the main facts and details mentioned in the uploaded document.`
- **LLM Response:** Extracted start date (December 16, 2026), location (Kochi, Kerala), all 4 covered modules, coordinator (**Meera Nair**), and assessment criteria.

![PDF Summarization Response](Results/Screenshot%202026-12-31%20150724.png)

![PDF Key Facts Response](Results/Screenshot%202026-12-31%20150804.png)

#### PDF Unavailable Information Check

- **Prompt:** `What is the CEO's phone number and office zip code in this document?`
- **LLM Response:** `This information is not available in the uploaded document.`

![PDF Unavailable Information Response](Results/Screenshot%202026-12-31%20150820.png)

---

### 3. File Validation & Exception Handling

Uploading an empty file (`hi.txt`, `0.0B`) shows a clear error banner (`The uploaded file is empty (0 bytes).`) instead of calling the LLM or crashing.

![Empty File Validation Error](Results/Screenshot%202026-12-31%20151001.png)

---

### 4. Existing Chatbot Features Still Working

Switching **Response Mode** to **Function Calling (Tools)** continues working normally (here running `get_weather` via Open-Meteo for London).

![Existing Function Calling Mode Working](Results/Screenshot%202026-12-31%20151020.png)

---

## Observations & Challenges

- **Resetting File Pointer Across Reruns:** Calling `uploaded_file.seek(0)` before reading ensures Streamlit reruns do not read `0` bytes from an already-read upload stream.
- **Grounding Reduces Hallucination:** Explicitly instructing Groq to respond `"This information is not available in the uploaded document."` prevented guessing when asked for missing CEO phone or zip code details across both TXT and PDF files.
- **Validation Prevents Crashes:** Empty files, unsupported extensions, oversized uploads (> 5 MB), invalid UTF-8 text, encrypted PDFs, and unreadable PDFs are all caught cleanly in `document_helper.py`.
- **Context Limit Management:** Long documents are trimmed to `12,000` characters and conversation history is limited to the latest 10 turns so requests fit within Groq's context window.
- **Clean Modular Structure:** Keeping document handling in `document_helper.py` kept `main.py` simple and ensured Function Calling, Normal Chat, Structured JSON, and Resume Extraction continue working smoothly.
