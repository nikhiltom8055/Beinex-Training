"""
main.py
Main Streamlit chatbot application.
Keeps the UI simple by calling separate helper files for:
- Settings & presets (config.py)
- PDF/TXT validation, extraction & prompt grounding (document_helper.py)
- Calculator & Open-Meteo weather tools (tool_runner.py -> calculator_tool.py, weather_tool.py)
- Structured JSON & Pydantic validation (structured_helper.py)
- Chat display helpers (ui_helper.py)
"""

import os
import streamlit as st
from groq import Groq, GroqError

# Import constants and .env setup from config.py
from config import (
    DOCUMENT_PROMPTS,
    MODEL_NAME,
    RESPONSE_MODES,
    SAMPLE_RESUME_TEXT,
    SYSTEM_PRESETS,
    TECHNIQUE_EXAMPLES,
    TOOL_EXAMPLES,
)

# Import PDF/TXT validation & extraction helpers
from document_helper import build_document_system_prompt, extract_document_text

# Import structured JSON helpers from structured_helper.py
from structured_helper import (
    ResumeProfile,
    StructuredAnswer,
    format_resume_profile,
    format_structured_answer,
    get_json_instruction,
    validate_json_response,
)

# Import function-calling runner and UI display helper
from tool_runner import run_chat_with_tools
from ui_helper import display_assistant_message


def update_preset_prompt():
    """Update the System Prompt text box when a user chooses a preset."""
    chosen = st.session_state.selected_preset
    if chosen != "Custom":
        st.session_state.system_prompt = SYSTEM_PRESETS[chosen]


# ==============================================================================
# 1. PAGE SETUP, API KEY CHECK & SESSION STATE
# ==============================================================================

st.set_page_config(page_title="My AI Chatbot", page_icon="🤖")
st.title("My AI Chatbot")
st.caption(
    "Streamlit + Groq chatbot with Document Analysis (PDF/TXT), "
    "Function Calling, and Structured Outputs"
)

# Stop cleanly if GROQ_API_KEY is missing from .env
api_key = os.getenv("GROQ_API_KEY")
if not api_key or api_key == "your_groq_api_key_here":
    st.error("Groq API key not found. Please add GROQ_API_KEY to your .env file.")
    st.stop()

client = Groq(api_key=api_key)

# Initialize session_state keys once so chat history and settings persist across reruns
if "messages" not in st.session_state:
    st.session_state.messages = []
if "selected_preset" not in st.session_state:
    st.session_state.selected_preset = "Helpful Tutor (Simple)"
if "system_prompt" not in st.session_state:
    st.session_state.system_prompt = SYSTEM_PRESETS["Helpful Tutor (Simple)"]


# ==============================================================================
# 2. SIDEBAR CONTROLS
# ==============================================================================

with st.sidebar:
    st.header("Chatbot Settings")

    # Mode selector (Function Calling, Normal Chat, Structured JSON, Resume Extraction)
    response_mode = st.radio(
        "Response Mode",
        options=RESPONSE_MODES,
        help="Choose Tool Calling (Calculator & Weather), normal chat, or Pydantic JSON modes.",
    )

    st.divider()

    # Configurable system prompt presets and text editor
    st.selectbox(
        "System Prompt Preset",
        options=list(SYSTEM_PRESETS.keys()),
        key="selected_preset",
        on_change=update_preset_prompt,
    )

    system_prompt = st.text_area(
        "Configurable System Prompt",
        key="system_prompt",
        height=100,
        help="Controls the chatbot's behaviour, tone, and response style.",
    )

    # Lower default temperature for document analysis, tools, and JSON; higher for normal chat
    if response_mode == "Normal Conversational":
        default_temp = 0.7
    elif response_mode in ("Document Analysis (PDF / TXT)", "Function Calling (Tools)"):
        default_temp = 0.2
    else:
        default_temp = 0.1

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

    run_doc_example = False
    chosen_doc_prompt = None
    run_tool_example = False
    chosen_tool_prompt = None
    run_sample_resume = False
    run_example = False
    chosen_technique = None

    # Show mode-specific quick test buttons in the sidebar
    if response_mode == "Document Analysis (PDF / TXT)":
        chosen_doc_prompt = st.selectbox(
            "Document Quick Prompts",
            options=list(DOCUMENT_PROMPTS.keys()),
        )
        run_doc_example = st.button("Run Document Prompt", use_container_width=True)
    elif response_mode == "Function Calling (Tools)":
        chosen_tool_prompt = st.selectbox(
            "Tool Test Prompts",
            options=list(TOOL_EXAMPLES.keys()),
        )
        run_tool_example = st.button("Run Tool Prompt", use_container_width=True)
    elif response_mode == "Resume Information Extraction":
        st.caption("Sample resume ready to test extraction:")
        run_sample_resume = st.button("Extract Sample Resume", use_container_width=True)
    else:
        chosen_technique = st.selectbox(
            "Prompting Technique Lab",
            options=list(TECHNIQUE_EXAMPLES.keys()),
        )
        run_example = st.button("Run Example Prompt", use_container_width=True)

    st.divider()

    history_counter = st.empty()
    history_counter.caption(f"Messages in history: {len(st.session_state.messages)}")

    if st.button("Clear Conversation History", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# ==============================================================================
# 3. MAIN CHAT AREA & USER INPUT
# ==============================================================================

active_system_text = system_prompt.strip() or "None"
st.info(f"**Mode:** {response_mode}  \n**Active System Prompt:** {active_system_text}")

# Document Upload & Content Preview panel (shown in Document Analysis mode)
doc_info = None
summarize_clicked = False
if response_mode == "Document Analysis (PDF / TXT)":
    uploaded_file = st.file_uploader(
        "Upload a PDF or TXT document",
        type=["pdf", "txt"],
        help="Maximum size: 5 MB. Text is extracted and sent to Groq for summarization or Q&A.",
    )
    if uploaded_file is not None:
        doc_info, doc_error = extract_document_text(uploaded_file)
        if doc_error:
            st.error(doc_error)
        else:
            st.success(
                f"Loaded **{doc_info['name']}** "
                f"({doc_info['pages']} page(s), {doc_info['words']} words)"
            )
            if doc_info["was_trimmed"]:
                st.warning("Document text was trimmed to fit the LLM context limit.")
            with st.expander("View Extracted Document Content"):
                st.text_area(
                    "Extracted Text",
                    value=doc_info["text"],
                    height=200,
                    disabled=True,
                )
            summarize_clicked = st.button("Summarize Uploaded Document")

# Render previous messages from session_state
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if message["role"] == "assistant":
            display_assistant_message(message)
        else:
            st.markdown(message["content"])

# Hint text changes based on mode
if response_mode == "Document Analysis (PDF / TXT)":
    input_hint = "Ask a question about the uploaded document..."
elif response_mode == "Function Calling (Tools)":
    input_hint = "Ask a math question, ask for city weather, or chat normally..."
elif response_mode == "Resume Information Extraction":
    input_hint = "Paste resume text to extract details..."
else:
    input_hint = "Type your message here..."

# Accept input from the chat box OR from a sidebar/upload action button
active_prompt = st.chat_input(input_hint)
if not active_prompt and summarize_clicked:
    active_prompt = DOCUMENT_PROMPTS["Summarize Document"]
elif not active_prompt and run_doc_example and chosen_doc_prompt:
    active_prompt = DOCUMENT_PROMPTS[chosen_doc_prompt]
elif not active_prompt and run_tool_example and chosen_tool_prompt:
    active_prompt = TOOL_EXAMPLES[chosen_tool_prompt]
elif not active_prompt and run_sample_resume:
    active_prompt = SAMPLE_RESUME_TEXT
elif not active_prompt and run_example and chosen_technique:
    active_prompt = TECHNIQUE_EXAMPLES[chosen_technique]


# ==============================================================================
# 4. GENERATE RESPONSE & HANDLE ERRORS
# ==============================================================================

if active_prompt and response_mode == "Document Analysis (PDF / TXT)" and doc_info is None:
    st.warning("Please upload a valid PDF or TXT document first.")
elif active_prompt:
    # Show and store the user's message
    with st.chat_message("user"):
        st.markdown(active_prompt)
    st.session_state.messages.append({"role": "user", "content": active_prompt})

    # Prepare messages to send to Groq (system prompt + recent chat history)
    api_messages = []
    system_parts = []

    if response_mode == "Document Analysis (PDF / TXT)":
        api_messages.append(
            {"role": "system", "content": build_document_system_prompt(system_prompt, doc_info)}
        )
    else:
        if system_prompt.strip():
            system_parts.append(system_prompt.strip())
        if response_mode in ("Structured JSON (Pydantic)", "Resume Information Extraction"):
            system_parts.append(get_json_instruction(response_mode))

        if system_parts:
            api_messages.append({"role": "system", "content": "\n\n".join(system_parts)})

    # Keep the latest 10 turns so history stays within LLM context limits
    for msg in st.session_state.messages[-10:]:
        api_messages.append({"role": msg["role"], "content": msg["content"]})

    # Call the right backend helper based on the selected Response Mode
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # 1) Document Analysis Mode (Summarization & Grounded Q&A)
                if response_mode == "Document Analysis (PDF / TXT)":
                    response = client.chat.completions.create(
                        model=MODEL_NAME,
                        messages=api_messages,
                        temperature=temperature,
                        max_completion_tokens=2048,
                    )
                    raw_answer = (response.choices[0].message.content or "").strip()

                    if not raw_answer:
                        st.warning("The model returned an empty response. Please try again.")
                        st.session_state.messages.pop()
                    else:
                        assistant_entry = {"role": "assistant", "content": raw_answer}
                        display_assistant_message(assistant_entry)
                        st.session_state.messages.append(assistant_entry)

                # 2) Function Calling Mode (Calculator & Open-Meteo Weather)
                elif response_mode == "Function Calling (Tools)":
                    final_answer, tool_traces = run_chat_with_tools(
                        client=client,
                        model_name=MODEL_NAME,
                        api_messages=api_messages,
                        temperature=temperature,
                    )

                    if not final_answer:
                        st.warning("The model returned an empty response. Please try again.")
                        st.session_state.messages.pop()
                    else:
                        assistant_entry = {
                            "role": "assistant",
                            "content": final_answer,
                            "tool_traces": tool_traces,
                        }
                        display_assistant_message(assistant_entry)
                        st.session_state.messages.append(assistant_entry)

                # 2) Normal Conversational Mode
                elif response_mode == "Normal Conversational":
                    response = client.chat.completions.create(
                        model=MODEL_NAME,
                        messages=api_messages,
                        temperature=temperature,
                        max_completion_tokens=2048,
                    )
                    raw_answer = (response.choices[0].message.content or "").strip()

                    if not raw_answer:
                        st.warning("The model returned an empty response. Please try again.")
                        st.session_state.messages.pop()
                    else:
                        assistant_entry = {"role": "assistant", "content": raw_answer}
                        display_assistant_message(assistant_entry)
                        st.session_state.messages.append(assistant_entry)

                # 3) Structured JSON & Resume Extraction Modes (Pydantic validation)
                else:
                    response = client.chat.completions.create(
                        model=MODEL_NAME,
                        messages=api_messages,
                        temperature=temperature,
                        max_completion_tokens=2048,
                        response_format={"type": "json_object"},
                    )
                    raw_answer = (response.choices[0].message.content or "").strip()

                    if not raw_answer:
                        st.warning("The model returned an empty response. Please try again.")
                        st.session_state.messages.pop()
                    else:
                        if response_mode == "Structured JSON (Pydantic)":
                            model_class = StructuredAnswer
                        else:
                            model_class = ResumeProfile

                        validated_data, error_message = validate_json_response(raw_answer, model_class)

                        if error_message:
                            st.error(error_message)
                            with st.expander("View Raw Model Output"):
                                st.code(raw_answer)
                            st.session_state.messages.pop()
                        else:
                            data_dict = validated_data.model_dump()
                            if response_mode == "Structured JSON (Pydantic)":
                                readable_text = format_structured_answer(data_dict)
                            else:
                                readable_text = format_resume_profile(data_dict)

                            assistant_entry = {
                                "role": "assistant",
                                "content": readable_text,
                                "structured": data_dict,
                            }
                            display_assistant_message(assistant_entry)
                            st.session_state.messages.append(assistant_entry)

                history_counter.caption(f"Messages in history: {len(st.session_state.messages)}")

            except GroqError as err:
                st.error(f"Groq API error: {err}")
                st.session_state.messages.pop()
            except Exception as err:
                st.error(f"Unexpected error: {err}")
                st.session_state.messages.pop()
