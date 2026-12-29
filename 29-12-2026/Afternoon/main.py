import json       # Used to convert JSON text from the AI into Python dictionaries
import os         # Used to read environment variables like GROQ_API_KEY
from pathlib import Path  # Used to build reliable file paths on Windows/Mac/Linux

import streamlit as st                      # Builds the web UI for the chatbot
from dotenv import load_dotenv              # Loads key=value pairs from the .env file
from groq import Groq, GroqError            # Groq API client and base error class
from pydantic import BaseModel, Field, ValidationError  # Validates JSON structure & types


# ==============================================================================
# 1. ENVIRONMENT & MODEL SETUP
# ==============================================================================

# Find the .env file located in the same folder as this main.py file
env_file_path = Path(__file__).resolve().parent / ".env"

# Load variables from .env into os.environ (override=True refreshes changes immediately)
load_dotenv(dotenv_path=env_file_path, override=True)

# Name of the Groq AI model used for generating responses
MODEL_NAME = "openai/gpt-oss-20b"


# ==============================================================================
# 2. PRESET SYSTEM PROMPTS & SAMPLE INPUTS
# ==============================================================================

# Different AI personalities the user can choose in the sidebar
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
    "Custom": "",  # Lets the user write their own system prompt without overwriting it
}

# Ready-made prompts for testing prompting techniques in the sidebar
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

# Built-in sample resume text so users can test Resume Extraction with one click
SAMPLE_RESUME_TEXT = (
    "Ananya Nair | ananya.nair@email.com | Kochi, Kerala\n"
    "Education: B.Tech in Computer Science, CUSAT (2024)\n"
    "Skills: Python, SQL, Pandas, Streamlit, FastAPI, Git\n"
    "Experience:\n"
    "- AI Specialist Trainee at Beinex (Dec 2025 - Present): Built LLM chatbots with Groq and Streamlit.\n"
    "- Data Analyst Intern at TechWave Solutions (May 2024 - Nov 2024): Cleaned datasets in Python and wrote PostgreSQL reports."
)

# The 3 chat modes shown in the sidebar radio buttons
RESPONSE_MODES = [
    "Normal Conversational",
    "Structured JSON (Pydantic)",
    "Resume Information Extraction",
]


# ==============================================================================
# 3. PYDANTIC MODELS (EXPECTED JSON STRUCTURES)
# ==============================================================================

class StructuredAnswer(BaseModel):
    """Defines the required shape for 'Structured JSON (Pydantic)' replies."""

    topic: str = Field(min_length=1)         # Required non-empty title
    summary: str = Field(min_length=1)       # Required non-empty explanation
    key_points: list[str] = Field(min_length=1)  # Required list with at least 1 bullet
    example: str | None = None               # Optional example (can be None/null)


class WorkExperience(BaseModel):
    """Defines the shape of each job entry inside a resume."""

    role: str = Field(min_length=1)          # Required job title
    company: str = Field(min_length=1)       # Required company name
    duration: str | None = None              # Optional dates (can be None/null)


class ResumeProfile(BaseModel):
    """Defines the required shape for 'Resume Information Extraction' replies."""

    name: str = Field(min_length=1)          # Required candidate name
    education: list[str] = Field(min_length=1)   # Required list of degrees (at least 1)
    skills: list[str] = Field(min_length=1)      # Required list of skills (at least 1)
    work_experience: list[WorkExperience] = Field(default_factory=list)  # Defaults to [] if missing
    email: str | None = None                 # Optional email address
    location: str | None = None              # Optional city/location


# ==============================================================================
# 4. HELPER FUNCTIONS FOR VALIDATION & DISPLAY
# ==============================================================================

def clean_json_text(raw_text):
    """Remove ```json and ``` wrappers if the AI puts them around JSON."""
    text = raw_text.strip()                      # Remove extra spaces/newlines at start & end
    if text.startswith("```"):                   # Check if output starts with a markdown fence
        lines = text.splitlines()                # Split text into a list of individual lines
        lines = lines[1:]                        # Drop the first line (```json or ```)
        if lines and lines[-1].strip() == "```": # Check if the last line is a closing ```
            lines = lines[:-1]                   # Drop the closing ``` line
        text = "\n".join(lines).strip()          # Join remaining lines back into one string
    return text


def validate_json_response(raw_text, model_class):
    """Parse AI output as JSON and validate all fields using a Pydantic model."""
    cleaned_text = clean_json_text(raw_text)     # First remove any ```json fences

    # Step A: Try converting the text into a Python dictionary
    try:
        json_data = json.loads(cleaned_text)
    except json.JSONDecodeError as error:
        # Return None (no data) and a clear syntax error message if JSON is broken
        message = f"Invalid JSON response: {error.msg} (line {error.lineno}, column {error.colno})."
        return None, message

    # Step B: Try validating the dictionary against the Pydantic model rules
    try:
        validated_object = model_class.model_validate(json_data)
        return validated_object, None            # Success: return validated model and no error
    except ValidationError as error:
        # Collect every missing or invalid field name and its error description
        problems = []
        for item in error.errors():
            field_name = ".".join(str(part) for part in item["loc"])
            if not field_name:
                field_name = "root"
            problems.append(f"`{field_name}`: {item['msg']}")
        message = "Pydantic validation failed (missing or invalid fields): " + "; ".join(problems)
        return None, message


def get_json_instruction(mode):
    """Build the system instruction telling the AI exact JSON keys to return."""
    if mode == "Structured JSON (Pydantic)":
        return (
            "Respond ONLY with a valid JSON object matching:\n"
            '{"topic": "short title", "summary": "clear explanation", '
            '"key_points": ["point 1", "point 2"], "example": "short example or null"}'
        )

    # Otherwise, we are in Resume Information Extraction mode
    return (
        "Extract resume details and respond ONLY with a valid JSON object matching:\n"
        '{"name": "full name", "education": ["degree"], "skills": ["skill"], '
        '"work_experience": [{"role": "title", "company": "name", "duration": "dates or null"}], '
        '"email": "email or null", "location": "city or null"}'
    )


def format_structured_answer(data):
    """Turn a validated StructuredAnswer dictionary into readable chat Markdown."""
    text = f"### {data['topic']}\n\n"            # Show topic as a heading
    text += f"{data['summary']}\n\n"             # Show summary paragraph
    text += "**Key Points:**\n"                  # Add section label for bullet points
    for point in data["key_points"]:             # Loop through each bullet point
        text += f"- {point}\n"                   # Add as a Markdown bullet item

    if data.get("example"):                      # Only add Example line if one was provided
        text += f"\n**Example:** {data['example']}"
    return text


def format_resume_profile(data):
    """Turn a validated ResumeProfile dictionary into readable chat Markdown."""
    # Show 'Not provided' if optional email or location is missing/None
    email = data.get("email") or "Not provided"
    location = data.get("location") or "Not provided"

    text = f"### Extracted Profile: {data['name']}\n\n"  # Candidate name heading
    text += f"- **Email:** {email}\n"
    text += f"- **Location:** {location}\n\n"

    text += "**Education:**\n"
    for item in data["education"]:               # List each degree/qualification
        text += f"- {item}\n"

    skill_tags = []
    for skill in data["skills"]:                 # Format each skill as inline code (`Python`)
        skill_tags.append(f"`{skill}`")
    text += "\n**Skills:** " + ", ".join(skill_tags) + "\n\n"

    text += "**Work Experience:**\n"
    experiences = data.get("work_experience", [])
    if experiences:                              # If work history exists, format each job
        for exp in experiences:
            if exp.get("duration"):
                text += f"- **{exp['role']}** at {exp['company']} ({exp['duration']})\n"
            else:
                text += f"- **{exp['role']}** at {exp['company']}\n"
    else:                                        # If list is empty, show a clear fallback
        text += "- None listed\n"

    return text


def display_assistant_message(message):
    """Display an assistant message and an expandable box for its JSON (if present)."""
    st.markdown(message["content"])              # Render the readable Markdown text
    if "structured" in message and message["structured"] is not None:
        with st.expander("View Validated JSON"): # Collapsible panel for raw validated JSON
            st.json(message["structured"])       # Pretty-print the dictionary as JSON


def update_preset_prompt():
    """Sync the System Prompt text box whenever the user picks a different preset."""
    chosen = st.session_state.selected_preset    # Read newly selected dropdown value
    if chosen != "Custom":                       # Do not overwrite text if 'Custom' is picked
        st.session_state.system_prompt = SYSTEM_PRESETS[chosen]


# ==============================================================================
# 5. PAGE HEADER, API KEY CHECK & SESSION STATE
# ==============================================================================

st.set_page_config(page_title="My AI Chatbot", page_icon="🤖")  # Browser tab title & icon
st.title("My AI Chatbot")                                       # Main page heading
st.caption("Streamlit + Groq chatbot with structured JSON outputs, Pydantic validation, and resume extraction")

# Read GROQ_API_KEY and stop the app cleanly if missing or still placeholder
api_key = os.getenv("GROQ_API_KEY")
if not api_key or api_key == "your_groq_api_key_here":
    st.error("Groq API key not found. Please add GROQ_API_KEY to your .env file.")
    st.stop()

client = Groq(api_key=api_key)                   # Create authenticated Groq API client

# Create session_state keys once so values survive Streamlit page reruns
if "messages" not in st.session_state:
    st.session_state.messages = []               # Stores list of chat turns
if "selected_preset" not in st.session_state:
    st.session_state.selected_preset = "Helpful Tutor (Simple)"
if "system_prompt" not in st.session_state:
    st.session_state.system_prompt = SYSTEM_PRESETS["Helpful Tutor (Simple)"]


# ==============================================================================
# 6. SIDEBAR CONTROLS
# ==============================================================================

with st.sidebar:
    st.header("Chatbot Settings")

    # Let the user pick Normal chat, Structured JSON, or Resume Extraction
    response_mode = st.radio(
        "Response Mode",
        options=RESPONSE_MODES,
        help="Switch between free-text chat, Pydantic-validated JSON answers, and resume extraction.",
    )

    st.divider()

    # Dropdown for system prompt presets (calls update_preset_prompt when changed)
    st.selectbox(
        "System Prompt Preset",
        options=list(SYSTEM_PRESETS.keys()),
        key="selected_preset",
        on_change=update_preset_prompt,
    )

    # Editable text box holding the active system prompt
    system_prompt = st.text_area(
        "Configurable System Prompt",
        key="system_prompt",
        height=100,
        help="Controls the chatbot's behaviour, tone, and response style.",
    )

    # Use 0.7 creativity by default for chat, or 0.1 for reliable JSON in structured modes
    default_temp = 0.7 if response_mode == "Normal Conversational" else 0.1
    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.5,
        value=default_temp,
        step=0.1,
        help="Lower = more focused/deterministic; higher = more creative.",
    )

    st.divider()
    st.subheader("Quick Actions")

    # Default button flags before checking which quick action is shown
    run_sample_resume = False
    run_example = False
    chosen_technique = None

    # Show Sample Resume button in Resume mode; show Prompting Lab in the other modes
    if response_mode == "Resume Information Extraction":
        st.caption("Sample resume ready to test extraction:")
        run_sample_resume = st.button("Extract Sample Resume", use_container_width=True)
    else:
        chosen_technique = st.selectbox(
            "Prompting Technique Lab",
            options=list(TECHNIQUE_EXAMPLES.keys()),
        )
        run_example = st.button("Run Example Prompt", use_container_width=True)

    st.divider()

    # Placeholder lets us update the message count after an AI reply finishes
    history_counter = st.empty()
    history_counter.caption(f"Messages in history: {len(st.session_state.messages)}")

    # Button to wipe conversation history and refresh the screen
    if st.button("Clear Conversation History", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# ==============================================================================
# 7. MAIN CHAT AREA (BANNER, HISTORY & USER INPUT)
# ==============================================================================

# Display the currently active mode and system prompt above the chat
active_system_text = system_prompt.strip() or "None"
st.info(f"**Mode:** {response_mode}  \n**Active System Prompt:** {active_system_text}")

# Re-display every saved message from st.session_state.messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if message["role"] == "assistant":
            display_assistant_message(message)
        else:
            st.markdown(message["content"])

# Set a helpful hint inside the chat input box depending on the selected mode
if response_mode == "Resume Information Extraction":
    input_hint = "Paste resume text to extract details..."
else:
    input_hint = "Type your message here..."

# Read typed text from the bottom chat input bar
typed_prompt = st.chat_input(input_hint)
active_prompt = typed_prompt

# If nothing was typed, check whether a sidebar quick-action button was clicked
if not active_prompt and run_sample_resume:
    active_prompt = SAMPLE_RESUME_TEXT
elif not active_prompt and run_example and chosen_technique:
    active_prompt = TECHNIQUE_EXAMPLES[chosen_technique]


# ==============================================================================
# 8. CALL GROQ API, VALIDATE JSON & UPDATE CHAT HISTORY
# ==============================================================================

if active_prompt:
    # 1) Show the user's message immediately and save it to session_state
    with st.chat_message("user"):
        st.markdown(active_prompt)
    st.session_state.messages.append({"role": "user", "content": active_prompt})

    # 2) Build the messages list that will be sent to the Groq API
    api_messages = []

    # Combine user's system prompt with JSON schema rules (when in a structured mode)
    system_parts = []
    if system_prompt.strip():
        system_parts.append(system_prompt.strip())
    if response_mode != "Normal Conversational":
        system_parts.append(get_json_instruction(response_mode))

    if system_parts:
        api_messages.append({"role": "system", "content": "\n\n".join(system_parts)})

    # Add conversation history (sending only role and content fields to the API)
    for msg in st.session_state.messages:
        api_messages.append({"role": msg["role"], "content": msg["content"]})

    # 3) Send the request to Groq and display the reply inside an assistant bubble
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # Call Groq normally for free-text, or with JSON mode enforced for structured modes
                if response_mode == "Normal Conversational":
                    response = client.chat.completions.create(
                        model=MODEL_NAME,
                        messages=api_messages,
                        temperature=temperature,
                        max_completion_tokens=2048,
                    )
                else:
                    response = client.chat.completions.create(
                        model=MODEL_NAME,
                        messages=api_messages,
                        temperature=temperature,
                        max_completion_tokens=2048,
                        response_format={"type": "json_object"},
                    )

                # Extract the returned text safely
                raw_answer = (response.choices[0].message.content or "").strip()

                # Case 1: Empty response from the model -> warn and undo saved user message
                if not raw_answer:
                    st.warning("The model returned an empty response. Please try again.")
                    st.session_state.messages.pop()

                # Case 2: Normal conversational response -> show and save directly
                elif response_mode == "Normal Conversational":
                    st.markdown(raw_answer)
                    st.session_state.messages.append({"role": "assistant", "content": raw_answer})

                # Case 3: Structured JSON or Resume Extraction -> validate with Pydantic
                else:
                    if response_mode == "Structured JSON (Pydantic)":
                        model_class = StructuredAnswer
                    else:
                        model_class = ResumeProfile

                    # Parse JSON and check against the chosen Pydantic model
                    validated_data, error_message = validate_json_response(raw_answer, model_class)

                    if error_message:
                        # Show clear validation error + raw output, and undo failed user turn
                        st.error(error_message)
                        with st.expander("View Raw Model Output"):
                            st.code(raw_answer)
                        st.session_state.messages.pop()
                    else:
                        # Convert validated Pydantic object to a Python dict
                        data_dict = validated_data.model_dump()

                        # Format the dictionary into readable Markdown for the chat UI
                        if response_mode == "Structured JSON (Pydantic)":
                            readable_text = format_structured_answer(data_dict)
                        else:
                            readable_text = format_resume_profile(data_dict)

                        # Save both readable text and structured dict, then display
                        assistant_entry = {
                            "role": "assistant",
                            "content": readable_text,
                            "structured": data_dict,
                        }
                        display_assistant_message(assistant_entry)
                        st.session_state.messages.append(assistant_entry)

                # Update the sidebar counter to reflect the new message count
                history_counter.caption(f"Messages in history: {len(st.session_state.messages)}")

            except GroqError as err:
                # Handle Groq-specific API errors (invalid key, rate limit, connection, etc.)
                st.error(f"Groq API error: {err}")
                st.session_state.messages.pop()
            except Exception as err:
                # Catch-all for any other unexpected runtime error
                st.error(f"Unexpected error: {err}")
                st.session_state.messages.pop()
