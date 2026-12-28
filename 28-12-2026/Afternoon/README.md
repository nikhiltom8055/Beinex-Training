# My AI Chatbot (Streamlit + Groq)

A simple AI chatbot built with **Python**, **Streamlit**, and the **Groq API** (`openai/gpt-oss-20b`).

## Features
- **Configurable System Prompt:** Choose a preset persona (*Helpful Tutor*, *Technical Expert*, *Concise Assistant*, *Step-by-Step Reasoner*) or write a *Custom* prompt.
- **Conversation History:** Remembers earlier turns using `st.session_state.messages` and shows the live message count.
- **Clear History Button:** Resets the chat back to `0` messages anytime.
- **Prompting Lab & Temperature Slider:** Test *Zero-Shot*, *Few-Shot*, *Chain-of-Thought*, and *Structured Role* prompts across temperatures `0.0`–`1.5`.
- **Safe API Key & Error Handling:** Loads `GROQ_API_KEY` from `.env` (excluded via `.gitignore`) and handles API errors cleanly.

---

## Project Files
```text
Afternoon/
├── main.py             # Streamlit chatbot app
├── .env                # Local API key (ignored by Git)
├── .gitignore          # Excludes .env, __pycache__/, .venv/
├── requirements.txt    # streamlit, groq, python-dotenv
├── README.md           # Project notes and results
└── Results/            # 33 captured screenshots
```

---

## How to Run

1. Open PowerShell in `28-12-2026\Afternoon`:
   ```powershell
   cd C:\Users\nikhi\OneDrive\Desktop\Beinex1\Beinex-Training\28-12-2026\Afternoon
   ```
2. Install packages (if needed) and add your key in `.env`:
   ```powershell
   pip install -r requirements.txt
   ```
   ```env
   GROQ_API_KEY=your_actual_groq_api_key
   ```
3. Start the app:
   ```powershell
   ..\..\..\.venv\Scripts\streamlit.exe run main.py
   ```

---

## Prompts, Responses & Observations

### 1. System Prompt Comparison (`temperature = 0.00`)
**User prompt:** `"What is a python Dictionary?"`

| Persona Preset | Response Summary |
|---|---|
| **Helpful Tutor (Simple)** | Used a real-world book analogy, key-points table, simple CRUD code, and a cheat sheet. |
| **Technical Expert** | Explained hash-table internals, *O(1)* lookup, hashable keys, Python 3.7+/3.8 order, methods, and comprehensions. |
| **Concise Assistant (Max 3 sentences)** | Answered in exactly 3 sentences covering key–value pairs, `dict[key]`, and `{}` / `dict()`. |
| **Step-by-Step Reasoner** | Showed 5 thinking steps first, then gave the final explanation, code, and common methods. |

### 2. Prompting Techniques (`temperature = 0.00`, `0.70`, `1.50`)

| Technique | Prompt Used | Responses (`0.00` / `0.70` / `1.50`) |
|---|---|---|
| **Zero-Shot** | `Classify this customer review as Positive, Negative, or Neutral. Review: The delivery was fast and the product quality is excellent. Return only the classification.` | `Positive` at all 3 temperatures |
| **Few-Shot** | `Convert the following information into JSON.` *(with 2 `John`/`Sarah` examples, then `Name: Alex`, `Age: 22`)* | `{"name": "Alex", "age": 22}` at all 3 temperatures |
| **Chain-of-Thought** | `A student scores 80, 75, and 90 in three exams. Solve step by step: 1. Identify... 2. Total... 3. Divide... 4. Final average.` | Total = `245`, Average ≈ `81.67` / `81.7` (`0.00` & `0.70`: detailed steps; `1.50`: compact table) |
| **Structured Role** | `Explain REST APIs to a beginner. Include: (1) definition, (2) 4 HTTP methods, and (3) one short real-world example. Keep it under 120 words.` | `0.00`: library `/books` example · `0.70`: weather app example · `1.50`: waiter analogy + coffee-shop `/menu` example |

### 3. Conversation History (`temperature = 0.70`)
- **Turn 1:** `"My name is Nikhil and I am building a chatbot in Python."` → Assistant greeted Nikhil and suggested Python chatbot tools (`Messages in history: 2`).
- **Turn 2:** `"What am I building and what language am I using?"` → Both *Concise Assistant* and *Step-by-Step Reasoner* accurately recalled **chatbot** and **Python** (`Messages in history: 4`).

### 4. Overall Observations (Accuracy, Relevance & Quality)

| Technique | Accuracy | Relevance | Quality Note |
|---|---|---|---|
| **System Prompts** | High | Matched each persona | Changing only the system prompt switched tone from beginner analogies to technical details or strict brevity. |
| **Zero-Shot** | 100% | Exact single word | Reliable for simple classification even at `1.50`. |
| **Few-Shot** | 100% | Exact JSON schema | Examples locked in key names and JSON formatting across all temperatures. |
| **Chain-of-Thought** | 100% | Followed all 4 steps | Showing intermediate math (`245 / 3`) made the answer easy to verify. |
| **Structured Role** | High | Under 120 words | Higher temperature (`1.50`) produced more creative analogies while keeping all required sections. |
| **Session History** | High | Recalled prior turns | Sending `st.session_state.messages` kept context accurate across turns. |

---

## Screenshots

Click any section below to view the screenshots:

<details open>
<summary><strong>1. Configurable System Prompts at Temperature 0.00 (12 screenshots)</strong></summary>

#### Helpful Tutor (Simple)

![Helpful Tutor 0.00 Part 1](Results/Screenshot%202026-12-28%20145855.png)

![Helpful Tutor 0.00 Part 2](Results/Screenshot%202026-12-28%20145900.png)

![Helpful Tutor 0.00 Part 3](Results/Screenshot%202026-12-28%20145905.png)

![Helpful Tutor 0.00 Part 4](Results/Screenshot%202026-12-28%20145914.png)

---

#### Technical Expert

![Technical Expert 0.00 Part 1](Results/Screenshot%202026-12-28%20145948.png)

![Technical Expert 0.00 Part 2](Results/Screenshot%202026-12-28%20145953.png)

![Technical Expert 0.00 Part 3](Results/Screenshot%202026-12-28%20150000.png)

![Technical Expert 0.00 Part 4](Results/Screenshot%202026-12-28%20150005.png)

---

#### Concise Assistant (Max 3 sentences)

![Concise Assistant 0.00](Results/Screenshot%202026-12-28%20150029.png)

---

#### Step-by-Step Reasoner

![Step-by-Step Reasoner 0.00 Part 1](Results/Screenshot%202026-12-28%20150056.png)

![Step-by-Step Reasoner 0.00 Part 2](Results/Screenshot%202026-12-28%20150105.png)

![Step-by-Step Reasoner 0.00 Part 3](Results/Screenshot%202026-12-28%20150115.png)

</details>

<details>
<summary><strong>2. Prompting Techniques at Temperature 0.00 (6 screenshots)</strong></summary>

#### Zero-Shot

![Zero-Shot 0.00](Results/Screenshot%202026-12-28%20145021.png)

---

#### Few-Shot

![Few-Shot 0.00](Results/Screenshot%202026-12-28%20145039.png)

---

#### Chain-of-Thought

![Chain-of-Thought 0.00 Part 1](Results/Screenshot%202026-12-28%20145220.png)

![Chain-of-Thought 0.00 Part 2](Results/Screenshot%202026-12-28%20145234.png)

![Chain-of-Thought 0.00 Part 3](Results/Screenshot%202026-12-28%20145241.png)

---

#### Structured Role

![Structured Role 0.00](Results/Screenshot%202026-12-28%20145303.png)

</details>

<details>
<summary><strong>3. Prompting Techniques at Temperature 0.70 (6 screenshots)</strong></summary>

#### Zero-Shot

![Zero-Shot 0.70](Results/Screenshot%202026-12-28%20144724.png)

---

#### Few-Shot

![Few-Shot 0.70](Results/Screenshot%202026-12-28%20144740.png)

---

#### Chain-of-Thought

![Chain-of-Thought 0.70 Part 1](Results/Screenshot%202026-12-28%20144759.png)

![Chain-of-Thought 0.70 Part 2](Results/Screenshot%202026-12-28%20144809.png)

![Chain-of-Thought 0.70 Part 3](Results/Screenshot%202026-12-28%20144823.png)

---

#### Structured Role

![Structured Role 0.70](Results/Screenshot%202026-12-28%20144837.png)

</details>

<details>
<summary><strong>4. Prompting Techniques at Temperature 1.50 (4 screenshots)</strong></summary>

#### Zero-Shot

![Zero-Shot 1.50](Results/Screenshot%202026-12-28%20145322.png)

---

#### Few-Shot

![Few-Shot 1.50](Results/Screenshot%202026-12-28%20145354.png)

---

#### Chain-of-Thought

![Chain-of-Thought 1.50](Results/Screenshot%202026-12-28%20145411.png)

---

#### Structured Role

![Structured Role 1.50](Results/Screenshot%202026-12-28%20145428.png)

</details>

<details>
<summary><strong>5. Conversation History & Context Retention at Temperature 0.70 (5 screenshots)</strong></summary>

#### Concise Assistant (Turn 1 → Turn 2)

![Concise History Turn 1](Results/Screenshot%202026-12-28%20151138.png)

![Concise History Turn 2](Results/Screenshot%202026-12-28%20151158.png)

---

#### Step-by-Step Reasoner (Turn 1 → Turn 2)

![Reasoner History Turn 1 Part 1](Results/Screenshot%202026-12-28%20151249.png)

![Reasoner History Turn 1 Part 2](Results/Screenshot%202026-12-28%20151255.png)

![Reasoner History Turn 2](Results/Screenshot%202026-12-28%20151313.png)

</details>
