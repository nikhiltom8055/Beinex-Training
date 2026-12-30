# My AI Chatbot – Function Calling (Calculator & Weather)

A beginner-friendly **Streamlit + Groq** chatbot (`openai/gpt-oss-20b`) enhanced with **Function Calling** for a **Calculator** tool and a live **Open-Meteo Weather** tool, while keeping all earlier chatbot features working.

Each feature lives in its own small Python file and is called by `main.py` when needed.

---

## Project Files

```text
Afternoon/
├── main.py                # Main Streamlit UI connecting all modules
├── config.py              # Loads .env and stores presets, modes & sample prompts
├── calculator_tool.py     # Calculator function + tool schema
├── weather_tool.py        # Open-Meteo weather lookup + tool schema
├── tool_runner.py         # Runs tools requested by Groq and returns results
├── structured_helper.py   # Pydantic models & JSON validation helpers
├── ui_helper.py           # Displays tool usage, arguments, outputs & replies
├── .env                   # API key & Open-Meteo URLs (ignored by Git)
├── .gitignore             # Excludes .env, __pycache__/, and .venv/
├── requirements.txt       # Required Python packages
├── README.md              # Project overview, tool runs, screenshots & notes
└── Results/               # App screenshots
```

---

## How to Run

1. Open PowerShell in `Beinex-Training\30-12-2026\Afternoon`.
2. Add your Groq key and Open-Meteo URLs to `.env`:
   ```env
   GROQ_API_KEY=your_actual_groq_api_key
   OPEN_METEO_GEO_URL=https://geocoding-api.open-meteo.com/v1/search
   OPEN_METEO_WEATHER_URL=https://api.open-meteo.com/v1/forecast
   ```
3. Run the app with Python:
   ```powershell
   ..\..\..\.venv\Scripts\python.exe -m streamlit run main.py
   ```

---

## App Overview & Quick Actions

The app opens in **Function Calling (Tools)** mode with sidebar controls for Response Mode, System Prompt Presets, Temperature (`0.0`–`1.5`), and **Quick Actions** test prompts.

![Chatbot Interface Overview](Results/Screenshot%202026-12-30%20153443.png)

![Quick Actions Tool Test Prompts](Results/Screenshot%202026-12-30%20153455.png)

---

## Sample Prompts, Tool Execution & Screenshots

### 1. Calculator Tool – Multiply Numbers

- **Prompt:** `What is 245 multiplied by 18?`
- **Selected Tool:** `calculate`
- **Function Arguments:** `{"operation": "multiply", "a": 245, "b": 18}`
- **Tool Output:** `{"operation": "multiply", "a": 245, "b": 18, "result": 4410}`
- **LLM Response:** `245 × 18 = 4,410.`

![Calculator Multiply Output](Results/Screenshot%202026-12-30%20153532.png)

---

### 2. Calculator Tool – Divide Numbers

- **Prompt:** `Divide 144 by 12.`
- **Selected Tool:** `calculate`
- **Function Arguments:** `{"operation": "divide", "a": 144, "b": 12}`
- **Tool Output:** `{"operation": "divide", "a": 144, "b": 12, "result": 12}`
- **LLM Response:** `Sure! 144 divided by 12 equals 12.`

![Calculator Divide Output](Results/Screenshot%202026-12-30%20153600.png)

![Calculator Divide Arguments and Output](Results/Screenshot%202026-12-30%20153609.png)

---

### 3. Weather Tool – Live Open-Meteo Forecast

- **Prompt:** `Tell me the weather in London right now.`
- **Selected Tool:** `get_weather`
- **Function Arguments:** `{"city": "London"}`
- **Tool Output:** Weather details from Open-Meteo (`Overcast`, `8.9 °C`, `77 %` humidity, `13.7 km/h` wind, `5.3 °C – 11.3 °C` daily range)
- **LLM Response:** Displays a clear bulleted weather summary for London.

![Weather London Output](Results/Screenshot%202026-12-30%20153646.png)

---

### 4. Error Handling – Divide by Zero

- **Prompt:** `Calculate 50 divided by 0.`
- **Selected Tool:** `calculate`
- **Function Arguments:** `{"operation": "divide", "a": 50, "b": 0}`
- **Tool Output:** `{"error": "Cannot divide by zero."}`
- **LLM Response:** Explains cleanly that division by zero is undefined without crashing the app.

![Error Handling Divide by Zero](Results/Screenshot%202026-12-30%20153711.png)

![Error Handling Divide by Zero Details](Results/Screenshot%202026-12-30%20153721.png)

---

### 5. Error Handling – Unknown City

- **Prompt:** `What is the weather in ZzzFakeCity123?`
- **Selected Tool:** `get_weather`
- **Function Arguments:** `{"city": "ZzzFakeCity123"}`
- **Tool Output:** `{"error": "City 'ZzzFakeCity123' was not found."}`
- **LLM Response:** Politely informs the user that the city could not be found.

![Error Handling Unknown City](Results/Screenshot%202026-12-30%20153743.png)

![Error Handling Unknown City Details](Results/Screenshot%202026-12-30%20153753.png)

