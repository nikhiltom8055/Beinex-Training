# Prompt Engineering & LLM Conversation Management – Forenoon Practice (28-12-2026)

Consolidated documentation for the five practice notebooks covering **Prompt Engineering Fundamentals**, **Message Roles**, **Zero-Shot vs. Few-Shot Prompting**, **Chain-of-Thought Prompting**, and **Conversation History & Context Management** using Python and the Groq API (`openai/gpt-oss-20b`).

---

## Files Included

| File | Topic |
|---|---|
| [Prompt_Engineering_Fundamentals.ipynb](Prompt_Engineering_Fundamentals.ipynb) | Weak vs. structured prompts, length constraints, table formatting, and context-aware prompting (`temperature=0.7`, `max_completion_tokens=500`) |
| [Message_Roles_Practice_Experiments.ipynb](Message_Roles_Practice_Experiments.ipynb) | Controlling tone, technical depth, and length using `system`, `user`, and `assistant` roles (`temperature=0.5`) |
| [Zero_shot_and_Few_shot_Prompting.ipynb](Zero_shot_and_Few_shot_Prompting.ipynb) | Classification and structured JSON extraction without examples vs. with examples (`temperature=0.2`, `max_completion_tokens=300`) |
| [Chain_of_Thought_Prompting.ipynb](Chain_of_Thought_Prompting.ipynb) | Direct vs. step-by-step and structured reasoning on math, coding, and logic tasks (`temperature=0.2`, `max_completion_tokens=500`) |
| [Conversation_History_and_Context_Management.ipynb](Conversation_History_and_Context_Management.ipynb) | Multi-turn `messages` history, follow-up questions, memory reset, and sliding window trimming (`temperature=0.7`, `max_completion_tokens=500`) |
| `.env` | Stores `GROQ_API_KEY` locally (excluded from Git via root `.gitignore`) |

---

## Setup & How to Run

1. Make sure dependencies (`groq`, `python-dotenv`) are installed in your `.venv`.
2. Store your API key in `28-12-2026/Forenoon/.env`:
   ```env
   GROQ_API_KEY=your_actual_groq_api_key
   ```
3. Open any of the `.ipynb` notebooks in Jupyter or VS Code with the `.venv` kernel and run cells from top to bottom.

---

## Prompts, Responses & Observations by Technique

### 1. Prompt Engineering Fundamentals (`Prompt_Engineering_Fundamentals.ipynb`)

| Experiment | Prompt Used | Observed LLM Response (Summary) |
|---|---|---|
| **1. Weak Prompt** | `"Explain Python functions."` | `## Python Functions – A Comprehensive Guide\n\nPython functions` *(cut off early at `max_completion_tokens=500`)* |
| **2. Structured (Good) Prompt** | `"Act as a Python instructor. Explain Python functions to a beginner. Include: 1. What is a function? 2. Why do we use functions? 3. Basic syntax. 4. A simple Python example. 5. Explanation of the example. Use simple English and organize the answer using headings and bullet points."` | Generated a 5-section beginner guide with headings, a 5-row benefits table (`Reusability`, `Organization`, `Readability`, `Maintainability`, `Testing`), syntax block, `greet(name)` example, and step-by-step explanation. |
| **3. Length Constraint** | `"Explain REST APIs in simple English. Keep the explanation within 100 words."` | Returned a single concise paragraph (~70 words) covering URLs, HTTP methods (`GET`, `POST`, `PUT`, `DELETE`), and JSON responses. |
| **4. Format Constraint** | `"Explain the difference between SQL and NoSQL. Present the answer in a comparison table with five differences."` | Produced a 5-row Markdown table (`Data Model`, `Query Language`, `Scalability`, `ACID Properties`, `Use-Cases`) followed by a one-sentence takeaway. |
| **5. Context-Aware Prompt** | `"I am an AI Specialist Trainee learning Python. Explain how Python is used in AI applications. Give three real-world examples and one simple Python code example."` | Tailored the answer to AI/ML workflows with a library table (`TensorFlow`, `PyTorch`, `scikit-learn`, `OpenCV`) and 3 real-world AI examples (disease diagnosis, recommendation engines, autonomous driving). |

**Observations (Accuracy, Relevance & Quality):**
- **Weak vs. Structured:** Without structure, the reasoning model spent tokens planning a broad guide and truncated after the title (`weak_prompt`). Adding role, audience, numbered sections, and formatting rules yielded a much clearer, well-structured beginner answer.
- **Constraints & Context:** Word-limit (`<= 100 words`) and table-format (`5 differences`) constraints were followed accurately, and adding the learner's role (`AI Specialist Trainee`) kept examples directly relevant to AI.

---

### 2. Message Roles (`Message_Roles_Practice_Experiments.ipynb`)

All three experiments used the **same user prompt** (`"Explain what a Python function is."`) while changing only the `system` role (`temperature=0.5`):

| Experiment | `system` Prompt | `max_completion_tokens` | Observed LLM Response (Summary) |
|---|---|---|---|
| **Basic Example** | `"You are a helpful Python tutor. Explain concepts in simple words."` *(user: `"What is a function in Python?"`)* | `300` | Explained a function as an `input -> function -> output` machine, included a comparison table, and showed `def function_name(...)` syntax. |
| **Experiment 1 – Simple** | `"You are a Python tutor. Explain everything in simple words."` | `300` | Used a "little machine" analogy, bullet points, and an `add_numbers(a, b)` example with a parts table *(cut off near the end of the table at 300 tokens)*. |
| **Experiment 2 – Technical** | `"You are an experienced Python developer. Explain concepts using technical terminology and practical code examples."` | `300` | Defined a function as a *first-class object* (`def` / `lambda`), used type hints (`def greet(name: str) -> str:`), and detailed syntax elements *(cut off at section 2 at 300 tokens)*. |
| **Experiment 3 – Short** | `"You are a concise AI assistant. Explain everything in a maximum of three sentences."` | `150` | Returned a complete, accurate 3-sentence summary covering `def`, arguments, `return`, and modularity without truncation. |

**Observations (Accuracy, Relevance & Quality):**
- **Role Control:** Changing only the `system` message dramatically changed vocabulary, structure, and tone while keeping the `user` prompt identical.
- **Token Budget:** At `max_completion_tokens=300`, detailed markdown tables in Experiments 1 and 2 truncated mid-output, whereas Experiment 3's 3-sentence constraint fit cleanly within `150` tokens and delivered the highest completeness.

---

### 3. Zero-Shot vs. Few-Shot Prompting (`Zero_shot_and_Few_shot_Prompting.ipynb`)

Evaluated at `temperature=0.2`, `max_completion_tokens=300`:

| Experiment | Technique | Prompt Summary | Observed LLM Response |
|---|---|---|---|
| **1. Product Review** | Zero-shot | `"Classify this customer review as Positive, Negative, or Neutral... Review: The delivery was fast and the product quality is excellent. Return only the classification."` | `Positive` |
| **2. Product Review** | Few-shot (3 examples) | Same target review preceded by 3 labeled examples (`Positive`, `Negative`, `Neutral`). | `Positive` |
| **3. Customer Service** | Zero-shot | `"Sentence: I am disappointed with the customer service. Return only the sentiment."` | `Negative` |
| **4. Helpful Service** | Few-shot (2 examples) | `"Sentence: The service was extremely helpful."` after 2 examples (`Positive`, `Negative`). | `Positive` |
| **5. JSON Extraction** | Few-shot (2 examples) | Convert `Name: Alex` / `Age: 22` into JSON matching `{"name": "John", "age": 25}` and `{"name": "Sarah", "age": 30}`. | `{"name": "Alex", "age": 22}` |

**Observations (Accuracy, Relevance & Quality):**
- **Zero-shot vs. Few-shot:** Both achieved 100% accuracy and returned clean, single-word labels for straightforward sentiment classification.
- **Format Consistency:** Few-shot prompting was especially valuable for structured JSON output—showing two examples ensured exact lowercase keys (`"name"`, `"age"`) and valid JSON with no extra prose.

---

### 4. Chain-of-Thought Prompting (`Chain_of_Thought_Prompting.ipynb`)

Evaluated at `temperature=0.2`, `max_completion_tokens=500`:

| Experiment | Prompt Type | Prompt Summary | Observed LLM Response |
|---|---|---|---|
| **1. Direct Question** | Direct | `"A shop sells 5 pens for ₹10 each. What is the total cost?"` | `The total cost is ₹5 pens × ₹10 each = **₹50**.` |
| **2. Step-by-Step** | CoT | `"A shop sells 5 pens for ₹10 each. Explain the solution in simple steps. Show the calculation and final answer."` | 5 numbered steps (`price per pen`, `count`, `5 × 10`, `50`, `Answer: ₹50`). |
| **3. Structured Problem** | Guided CoT | `"A student scores 80, 75 and 90 in three exams. Solve using this structure: 1. Identify... 2. Calculate total... 3. Divide... 4. Final average."` | Followed all 4 numbered steps: `[80, 75, 90]` → total `245` → `245 ÷ 3 ≈ 81.67` → average **`81.7`**. |
| **4. Programming** | Guided CoT + Code | `"Write a Python program to find the largest number in a list. First explain the approach... Then provide Python code. Finally, explain how the code works."` | Provided a 6-step algorithm, a complete `find_largest(numbers)` function with example usage, and a step-by-step code walkthrough *(explanation truncated near the end at 500 tokens)*. |
| **5. Logical Problem** | CoT | `"A person has 3 boxes. Each box contains 4 apples. How many apples are there in total?"` | 3 clear steps → `4 × 3 = 12` → `There are **12 apples** in total.` |

**Observations (Accuracy, Relevance & Quality):**
- **Reasoning Transparency:** All five calculations were 100% accurate. While direct prompting worked for simple arithmetic (`5 × 10 = ₹50`), step-by-step and structured CoT prompts made intermediate math (`245 ÷ 3 ≈ 81.67`) and algorithm logic (`find_largest`) easy to verify.
- **Note on Output Length:** Multi-part responses (approach + code + walkthrough) can approach `max_completion_tokens=500`, so increasing the token limit helps prevent cutoff on longer coding tasks.

---

### 5. Conversation History & Context Management (`Conversation_History_and_Context_Management.ipynb`)

Evaluated with a stateful `messages` list (`system` prompt: `"You are a helpful Python tutor. Explain concepts simply."`, `temperature=0.7`, `max_completion_tokens=500`):

| Test | Turns Executed | Observed Behavior & Response Summary |
|---|---|---|
| **1. Follow-up Questions (Topic Continuity)** | `"What is Python?"` → `"What are its advantages?"` → `"Where is it used?"` | Understood `"its"` and `"it"` as Python across turns, returning structured tables for advantages and 10 real-world domains. |
| **2. Code Context Follow-up** | `"Explain Python functions."` → `"Give me a simple example."` → `"Explain the code line by line."` | Referenced the exact `add(x, y=0)` function it generated in the previous turn and walked through lines 1–12 in a table. |
| **3. Personal Context Retention** | `"My name is Alex. I am learning Python."` → `"What programming language am I learning?"` → `"Suggest three beginner Python projects."` | Remembered both the user's name (`"Happy coding, Alex!"`) and the language (`Python`), then suggested 3 tailored starter projects. |
| **4. Resetting History** | Reset `messages` to `[system]` only → `"What programming language did I say I was learning?"` | Prior turns were cleared; the model replied `"You mentioned that you’re learning **Python**."` because the `system` prompt still identified it as a `"Python tutor"`, while user-specific details (`Alex`) were gone. |
| **5. History Limit (`MAX_MESSAGES = 10`)** | Kept `messages[:1] + messages[-(MAX_MESSAGES - 1):]` | Printed `Number of messages kept: 4` (`system`, `system`, `user`, `assistant`). Note: when `len(messages) <= MAX_MESSAGES`, slicing `messages[:1] + messages[-9:]` duplicates index `0` (`system`); adding an `if len(messages) > MAX_MESSAGES:` guard avoids duplicating the system message. |

**Observations (Accuracy, Relevance & Quality):**
- **Stateful Memory:** Sending the accumulated `messages` list enabled accurate pronoun resolution (`"its"`, `"the code"`) and personalized follow-ups without repeating context.
- **Windowing Edge Case:** Observing the `MAX_MESSAGES` slice output highlighted why guarding `if len(messages) > MAX_MESSAGES:` is important so the `system` prompt is not duplicated when conversations are short.

---

## Cross-Technique Comparison

| Technique | Best Use Case | Strengths Observed | Limitations Observed |
|---|---|---|---|
| **Prompt Engineering Fundamentals** | General Q&A, formatted reports | Clear structure, length & table constraints followed accurately | Vague prompts waste tokens or truncate |
| **Message Roles** | Controlling persona, tone, and audience | Clean separation between behavior rules (`system`) and tasks (`user`) | Long technical answers can hit tight `max_completion_tokens` caps |
| **Zero-Shot vs. Few-Shot** | Classification and structured extraction | Zero-shot handles simple labels well; few-shot locks in exact JSON schemas | Requires crafting representative examples for few-shot |
| **Chain-of-Thought** | Math, logic, and multi-step coding | Transparent intermediate steps make verification easy | Uses more output tokens than direct answers |
| **Conversation History** | Multi-turn tutors and chatbots | Enables follow-ups, pronoun resolution, and user memory | Token count grows every turn; window slicing needs length checks |
