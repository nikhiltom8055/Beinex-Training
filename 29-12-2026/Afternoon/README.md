# My AI Chatbot – Structured Outputs & Resume Extraction

A simple Streamlit chatbot powered by the **Groq API** (`openai/gpt-oss-20b`) and **Pydantic**. It builds on the earlier chatbot by adding structured JSON replies and resume information extraction while keeping normal chat and all previous controls working.

---

## What It Can Do

- **Switch Response Modes:** Choose between `Normal Conversational`, `Structured JSON (Pydantic)`, and `Resume Information Extraction` in the sidebar.
- **Pydantic Validation:** Checks every structured JSON reply against `StructuredAnswer` or `ResumeProfile` before displaying it.
- **Resume Information Extraction:** Pulls out `name`, `email`, `location`, `education`, `skills`, and `work_experience` from any resume text (or via the **Extract Sample Resume** button).
- **Handles Missing or Invalid Data:** Optional fields default cleanly to `"Not provided"` or `"None listed"`. Broken JSON or missing required fields show a clear error message instead of crashing the app.
- **All Previous Features Included:** Configurable system prompt presets, temperature slider (`0.0`–`1.5`), Prompting Technique Lab, conversation history (`st.session_state`), and a **Clear Conversation History** button.

---

## Project Files

```text
Afternoon/
├── main.py             # Streamlit chatbot with Pydantic models & extraction
├── .env                # Local GROQ_API_KEY (excluded from Git)
├── .gitignore          # Ignores .env, __pycache__/, and .venv/
├── requirements.txt    # streamlit, groq, python-dotenv, pydantic
├── README.md           # Project guide and screenshots
└── Results/            # Captured app screenshots
```

---

## How to Run

1. Open PowerShell in `29-12-2026\Afternoon`:
   ```powershell
   cd C:\Users\nikhi\OneDrive\Desktop\Beinex1\Beinex-Training\29-12-2026\Afternoon
   ```
2. Make sure packages are installed and your key is in `.env`:
   ```powershell
   pip install -r requirements.txt
   ```
   ```env
   GROQ_API_KEY=your_actual_groq_api_key
   ```
3. Start Streamlit:
   ```powershell
   ..\..\..\.venv\Scripts\streamlit.exe run main.py
   ```

---

## Screenshots

### 1. Normal Conversational Mode

Existing chat, system prompt, and temperature controls continue working as before.

![Normal Conversational Mode](Results/Screenshot%202026-12-29%20142842.png)

---

### 2. Structured JSON Mode (`StructuredAnswer`)

Returns a clean, readable breakdown alongside the Pydantic-validated JSON view.

![Structured JSON Readable Output](Results/Screenshot%202026-12-29%20142925.png)

![Structured JSON Expanded View](Results/Screenshot%202026-12-29%20142941.png)

---

### 3. Resume Information Extraction (`ResumeProfile`)

#### Mode Selected

![Resume Extraction Mode](Results/Screenshot%202026-12-29%20143106.png)

#### Sample Resume Extraction (Ananya Nair)

![Sample Resume Input](Results/Screenshot%202026-12-29%20143119.png)

![Extracted Profile Ananya Nair](Results/Screenshot%202026-12-29%20143127.png)

#### Handling Missing Optional Fields (Rahul Menon)

When email, location, and work experience are absent, the app validates cleanly and shows `Not provided` / `None listed`.

![Minimal Resume Input](Results/Screenshot%202026-12-29%20143156.png)

![Extracted Profile Missing Optional Fields](Results/Screenshot%202026-12-29%20143203.png)
