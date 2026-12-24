# My AI Chatbot (Streamlit + Groq)

A simple, beginner-friendly AI chatbot built with **Python**, **Streamlit**, and the **Groq API** (`openai/gpt-oss-20b`).

## Features
- Interactive chat interface using `st.chat_message` and `st.chat_input`.
- Conversation history maintained across messages using `st.session_state.messages`.
- **Temperature** slider (`0.0`–`1.5`, default `0.7`, step `0.1`) to experiment with response focus vs. creativity.
- Response limit configured with `max_completion_tokens=500`.
- Secure `GROQ_API_KEY` loading from `.env` via `python-dotenv` (with missing-key error check).
- API error handling using `try`/`except` and `st.error()`.

## Project Structure
```text
Afternoon/
├── main.py             # Streamlit chatbot application
├── .env                # Stores GROQ_API_KEY (excluded from Git)
├── .gitignore          # Excludes .env, __pycache__/, .venv/, and temp files
├── requirements.txt    # Python dependencies (streamlit, groq, python-dotenv)
├── README.md           # Project documentation
└── Results/            # Verified chatbot output screenshots
    ├── Screenshot 2026-12-24 141520.png  # Temperature 0.00
    ├── Screenshot 2026-12-24 141549.png  # Temperature 0.70
    ├── Screenshot 2026-12-24 141615.png  # Temperature 1.50
    ├── Screenshot 2026-12-24 141812.png  # Python explanation response
    ├── Screenshot 2026-12-24 142036.png  # AI vs ML vs Deep Learning response
    └── Screenshot 2026-12-24 142152.png  # Streamlit overview response
```

## Installation & Setup

1. Open PowerShell in the `Afternoon` folder:
   ```powershell
   cd C:\Users\nikhi\OneDrive\Desktop\Beinex1\Beinex-Training\24-12-2026\Afternoon
   ```

2. Install the packages from `requirements.txt`:
   ```powershell
   pip install -r requirements.txt
   ```
   *(If using the workspace `.venv` without activating it: `..\..\..\.venv\Scripts\python.exe -m pip install -r requirements.txt`)*

3. Ensure `.env` contains your Groq API key:
   ```env
   GROQ_API_KEY=your_actual_groq_api_key
   ```
   `.gitignore` excludes `.env`, `.env.*`, `__pycache__/`, `*.py[cod]`, `.venv/`, `venv/`, `.ipynb_checkpoints/`, `.DS_Store`, and `Thumbs.db` so secrets and cache files are not committed to Git.

## How to Run

Run from inside the `Afternoon` folder (so `load_dotenv()` finds `.env`):

```powershell
streamlit run main.py
```

*(If running via the workspace `.venv` without activating it:)*
```powershell
..\..\..\.venv\Scripts\streamlit.exe run main.py
```

## Screenshots

All verified outputs captured from `http://localhost:8501` are stored in `Results/`:

### Temperature Experiment (`0.00` vs `0.70` vs `1.50`)

**1. Temperature `0.00` — Focused output (`"Suggest five unique names for an AI chatbot"`):**
![Temperature 0.00](Results/Screenshot%202026-12-24%20141520.png)

**2. Temperature `0.70` — Balanced output (`"Suggest five unique names for an AI chatbot."`):**
![Temperature 0.70](Results/Screenshot%202026-12-24%20141549.png)

**3. Temperature `1.50` — Creative output (`"Suggest five unique names for an AI chatbot."`):**
![Temperature 1.50](Results/Screenshot%202026-12-24%20141615.png)

### Chatbot Responses (`Temperature = 0.70`)

**4. `"What is Python? Explain in simple words."`**
![What is Python response](Results/Screenshot%202026-12-24%20141812.png)

**5. `"What is the difference between AI, ML and Deep Learning?"`**
![AI vs ML vs Deep Learning response](Results/Screenshot%202026-12-24%20142036.png)

**6. `"Tell me about Streamlit"`**
![Tell me about Streamlit response](Results/Screenshot%202026-12-24%20142152.png)
