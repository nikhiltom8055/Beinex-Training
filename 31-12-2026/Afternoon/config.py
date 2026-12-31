"""
config.py
Stores settings, prompt presets, sample inputs, and loads the .env file.
Keeping these settings here keeps main.py short and easy to read.
"""

from pathlib import Path         # Helps build safe file paths across Windows/Mac/Linux
from dotenv import load_dotenv   # Reads variables from the .env file


# Find the .env file in the same folder as this file
ENV_FILE_PATH = Path(__file__).resolve().parent / ".env"

# Load values from .env (GROQ_API_KEY, OPEN_METEO_GEO_URL, OPEN_METEO_WEATHER_URL)
load_dotenv(dotenv_path=ENV_FILE_PATH, override=True)

# Groq model used by the chatbot
MODEL_NAME = "openai/gpt-oss-20b"

# Available chatbot modes shown in the sidebar radio buttons
RESPONSE_MODES = [
    "Document Analysis (PDF / TXT)",
    "Function Calling (Tools)",
    "Normal Conversational",
    "Structured JSON (Pydantic)",
    "Resume Information Extraction",
]

# Built-in system prompt personalities for the sidebar dropdown
SYSTEM_PRESETS = {
    "Helpful Tutor (Simple)": (
        "You are a helpful AI tutor. Explain concepts in simple, beginner-friendly words."
    ),
    "Technical Expert": (
        "You are an experienced Python developer. Explain concepts using accurate technical "
        "terminology and concise code examples."
    ),
    "Concise Assistant (Max 3 sentences)": (
        "You are a concise AI assistant. Answer clearly in a maximum of three sentences."
    ),
    "Step-by-Step Reasoner": (
        "You are a careful problem solver. Explain your reasoning step by step before giving "
        "the final answer."
    ),
    "Custom": "",  # Keeps whatever the user types in the text box
}

# Sample prompts to quickly test Document Analysis mode
DOCUMENT_PROMPTS = {
    "Summarize Document": (
        "Summarize the uploaded document clearly in simple bullet points."
    ),
    "List Key Facts": (
        "List the main facts and details mentioned in the uploaded document."
    ),
    "Test Unavailable Info": (
        "What is the CEO's phone number and office zip code in this document?"
    ),
}

# Sample prompts to quickly test Function Calling (Calculator & Weather tools)
TOOL_EXAMPLES = {
    "Calculator: Multiply Numbers": "What is 245 multiplied by 18?",
    "Calculator: Divide Numbers": "Divide 144 by 12.",
    "Weather: Kochi": "What is the current weather in Kochi?",
    "Weather: London": "Tell me the weather in London right now.",
    "Error Handling: Divide by Zero": "Calculate 50 divided by 0.",
    "Error Handling: Unknown City": "What is the weather in ZzzFakeCity123?",
}

# Sample prompts to test prompting techniques in Normal / Structured modes
TECHNIQUE_EXAMPLES = {
    "Zero-Shot Prompting": (
        "Classify this customer review as Positive, Negative, or Neutral.\n\n"
        "Review: The delivery was fast and the product quality is excellent.\n\n"
        "Return only the classification."
    ),
    "Few-Shot Prompting": (
        "Convert the following information into JSON.\n\n"
        "Example 1:\nName: John\nAge: 25\nOutput: {\"name\": \"John\", \"age\": 25}\n\n"
        "Example 2:\nName: Sarah\nAge: 30\nOutput: {\"name\": \"Sarah\", \"age\": 30}\n\n"
        "Now convert:\nName: Alex\nAge: 22"
    ),
    "Chain-of-Thought Prompting": (
        "A student scores 80, 75, and 90 in three exams.\n\n"
        "Solve step by step:\n"
        "1. Identify the given marks.\n"
        "2. Calculate the total.\n"
        "3. Divide by the number of exams.\n"
        "4. Give the final average."
    ),
    "Structured Role Prompting": (
        "Explain REST APIs to a beginner.\n"
        "Include: (1) definition, (2) 4 HTTP methods, and (3) one short real-world example.\n"
        "Keep it under 120 words."
    ),
}

# Sample resume text so users can test Resume Extraction with one click
SAMPLE_RESUME_TEXT = (
    "Ananya Nair | ananya.nair@email.com | Kochi, Kerala\n"
    "Education: B.Tech in Computer Science, CUSAT (2024)\n"
    "Skills: Python, SQL, Pandas, Streamlit, FastAPI, Git\n"
    "Experience:\n"
    "- AI Specialist Trainee at Beinex (Dec 2025 - Present): Built LLM chatbots with Groq and Streamlit.\n"
    "- Data Analyst Intern at TechWave Solutions (May 2024 - Nov 2024): Cleaned datasets in Python and wrote PostgreSQL reports."
)
