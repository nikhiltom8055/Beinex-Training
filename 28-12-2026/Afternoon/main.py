import os
from pathlib import Path
import streamlit as st
from dotenv import load_dotenv
from groq import (
    APIConnectionError,
    APIStatusError,
    AuthenticationError,
    Groq,
    GroqError,
    RateLimitError,
)

# Load API key from .env in this folder
ENV_PATH = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=ENV_PATH, override=True)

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
    "Custom": "",
}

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

st.set_page_config(page_title="My AI Chatbot", page_icon="🤖")
st.title("My AI Chatbot")
st.caption("Streamlit + Groq chatbot with configurable system prompt, session history, and prompting experiments")

# Check API key
api_key = os.getenv("GROQ_API_KEY")
if not api_key or api_key == "your_groq_api_key_here":
    st.error("Groq API key not found. Please add GROQ_API_KEY to your .env file.")
    st.stop()

client = Groq(api_key=api_key)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "system_prompt" not in st.session_state:
    st.session_state.system_prompt = SYSTEM_PRESETS["Helpful Tutor (Simple)"]
if "selected_preset" not in st.session_state:
    st.session_state.selected_preset = "Helpful Tutor (Simple)"


def apply_preset():
    """Sync the configurable system prompt text area when a preset is chosen."""
    preset = st.session_state.selected_preset
    if preset != "Custom":
        st.session_state.system_prompt = SYSTEM_PRESETS[preset]


# Sidebar controls
with st.sidebar:
    st.header("Chatbot Settings")

    st.selectbox(
        "System Prompt Preset",
        options=list(SYSTEM_PRESETS.keys()),
        key="selected_preset",
        on_change=apply_preset,
    )

    system_prompt = st.text_area(
        "Configurable System Prompt",
        key="system_prompt",
        height=110,
        help="Controls the chatbot's behaviour, tone, and response style.",
    )

    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.5,
        value=0.7,
        step=0.1,
        help="Lower = more focused; higher = more creative.",
    )

    st.divider()
    st.subheader("Prompting Technique Lab")
    chosen_technique = st.selectbox(
        "Choose a technique example",
        options=list(TECHNIQUE_EXAMPLES.keys()),
    )
    run_example = st.button("Run Example Prompt", use_container_width=True)

    st.divider()
    history_counter = st.empty()
    history_counter.caption(f"Messages in history: {len(st.session_state.messages)}")
    if st.button("Clear Conversation History", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Show active system prompt summary
if system_prompt.strip():
    st.info(f"**Active System Prompt:** {system_prompt.strip()}")

# Display conversation history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept prompt either from chat input or from the Prompting Technique Lab button
typed_prompt = st.chat_input("Type your message here...")
active_prompt = typed_prompt or (TECHNIQUE_EXAMPLES[chosen_technique] if run_example else None)

if active_prompt:
    with st.chat_message("user"):
        st.markdown(active_prompt)

    st.session_state.messages.append({"role": "user", "content": active_prompt})

    api_messages = []
    if system_prompt.strip():
        api_messages.append({"role": "system", "content": system_prompt.strip()})
    api_messages.extend(st.session_state.messages)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=api_messages,
                    temperature=temperature,
                    max_completion_tokens=2048,
                )
                answer = (response.choices[0].message.content or "").strip()
                if not answer:
                    st.warning("The model returned an empty response. Please try again.")
                    st.session_state.messages.pop()
                else:
                    st.markdown(answer)
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                    history_counter.caption(f"Messages in history: {len(st.session_state.messages)}")
            except AuthenticationError:
                st.error("Authentication failed. Please verify GROQ_API_KEY in .env.")
            except RateLimitError:
                st.error("Rate limit reached. Please wait a moment and try again.")
            except APIConnectionError:
                st.error("Connection error. Check your internet connection and try again.")
            except APIStatusError as err:
                st.error(f"API error (status {err.status_code}): {err.message}")
            except GroqError as err:
                st.error(f"Groq error: {err}")
            except Exception as err:
                st.error(f"Unexpected error: {err}")
