"""
structured_helper.py
Contains the Pydantic models, JSON validation, and formatting helpers
used by Structured JSON mode and Resume Information Extraction mode.
"""

import json  # Used to parse JSON strings returned by the LLM
from pydantic import BaseModel, Field, ValidationError  # Validates JSON structure & types


# ==============================================================================
# PYDANTIC MODELS (EXPECTED JSON STRUCTURES)
# ==============================================================================

class StructuredAnswer(BaseModel):
    """Defines the required fields for 'Structured JSON (Pydantic)' replies."""

    topic: str = Field(min_length=1)             # Required non-empty title
    summary: str = Field(min_length=1)           # Required non-empty explanation
    key_points: list[str] = Field(min_length=1)  # Required list with at least 1 bullet
    example: str | None = None                   # Optional example (can be None/null)


class WorkExperience(BaseModel):
    """Defines one job entry inside a resume."""

    role: str = Field(min_length=1)              # Required job title
    company: str = Field(min_length=1)           # Required company name
    duration: str | None = None                  # Optional dates


class ResumeProfile(BaseModel):
    """Defines the required fields for 'Resume Information Extraction' replies."""

    name: str = Field(min_length=1)              # Required candidate name
    education: list[str] = Field(min_length=1)   # Required list of degrees
    skills: list[str] = Field(min_length=1)      # Required list of skills
    work_experience: list[WorkExperience] = Field(default_factory=list)
    email: str | None = None                     # Optional email
    location: str | None = None                  # Optional city/location


# ==============================================================================
# VALIDATION & FORMATTING FUNCTIONS
# ==============================================================================

def clean_json_text(raw_text):
    """Remove ```json and ``` markdown wrappers if the AI adds them."""
    text = raw_text.strip()
    if text.startswith("```"):
        lines = text.splitlines()[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        text = "\n".join(lines).strip()
    return text


def validate_json_response(raw_text, model_class):
    """Parse AI output as JSON and validate all fields using a Pydantic model."""
    cleaned_text = clean_json_text(raw_text)

    # Step 1: Parse string into a Python dictionary
    try:
        json_data = json.loads(cleaned_text)
    except json.JSONDecodeError as error:
        message = f"Invalid JSON response: {error.msg} (line {error.lineno}, column {error.colno})."
        return None, message

    # Step 2: Check dictionary fields against Pydantic model rules
    try:
        validated_object = model_class.model_validate(json_data)
        return validated_object, None
    except ValidationError as error:
        problems = []
        for item in error.errors():
            field_name = ".".join(str(part) for part in item["loc"]) or "root"
            problems.append(f"`{field_name}`: {item['msg']}")
        message = "Pydantic validation failed (missing or invalid fields): " + "; ".join(problems)
        return None, message


def get_json_instruction(mode):
    """Return the system instruction describing the expected JSON format."""
    if mode == "Structured JSON (Pydantic)":
        return (
            "Respond ONLY with a valid JSON object matching:\n"
            '{"topic": "short title", "summary": "clear explanation", '
            '"key_points": ["point 1", "point 2"], "example": "short example or null"}'
        )

    return (
        "Extract resume details and respond ONLY with a valid JSON object matching:\n"
        '{"name": "full name", "education": ["degree"], "skills": ["skill"], '
        '"work_experience": [{"role": "title", "company": "name", "duration": "dates or null"}], '
        '"email": "email or null", "location": "city or null"}'
    )


def format_structured_answer(data):
    """Turn a validated StructuredAnswer dictionary into readable chat Markdown."""
    text = f"### {data['topic']}\n\n"
    text += f"{data['summary']}\n\n"
    text += "**Key Points:**\n"
    for point in data["key_points"]:
        text += f"- {point}\n"

    if data.get("example"):
        text += f"\n**Example:** {data['example']}"
    return text


def format_resume_profile(data):
    """Turn a validated ResumeProfile dictionary into readable chat Markdown."""
    email = data.get("email") or "Not provided"
    location = data.get("location") or "Not provided"

    text = f"### Extracted Profile: {data['name']}\n\n"
    text += f"- **Email:** {email}\n"
    text += f"- **Location:** {location}\n\n"

    text += "**Education:**\n"
    for item in data["education"]:
        text += f"- {item}\n"

    skill_tags = [f"`{skill}`" for skill in data["skills"]]
    text += "\n**Skills:** " + ", ".join(skill_tags) + "\n\n"

    text += "**Work Experience:**\n"
    experiences = data.get("work_experience", [])
    if experiences:
        for exp in experiences:
            if exp.get("duration"):
                text += f"- **{exp['role']}** at {exp['company']} ({exp['duration']})\n"
            else:
                text += f"- **{exp['role']}** at {exp['company']}\n"
    else:
        text += "- None listed\n"

    return text
