"""
tool_runner.py
Connects the Calculator and Weather tools to the Groq LLM.
Handles tool selection, safe JSON parsing, function execution, and passing results back.
"""

import json  # Used to read tool arguments and convert results to JSON strings

from calculator_tool import CALCULATOR_TOOL_SCHEMA, calculate
from weather_tool import WEATHER_TOOL_SCHEMA, get_weather


# List of tool schemas sent to the Groq API
TOOLS = [CALCULATOR_TOOL_SCHEMA, WEATHER_TOOL_SCHEMA]

# Allowlist mapping tool names to actual Python functions (safer than eval/exec)
AVAILABLE_TOOLS = {
    "calculate": calculate,
    "get_weather": get_weather,
}


def execute_tool_call(tool_call):
    """
    Safely run one tool call requested by the LLM.
    Returns (trace_dict, result_dict).
    """
    tool_name = tool_call.function.name
    raw_arguments = tool_call.function.arguments or "{}"

    # Step 1: Convert the JSON argument text into a Python dictionary
    try:
        parsed_args = json.loads(raw_arguments)
    except json.JSONDecodeError:
        error_result = {"error": f"Invalid JSON arguments for tool '{tool_name}': {raw_arguments}"}
        trace = {"tool_name": tool_name, "arguments": raw_arguments, "output": error_result}
        return trace, error_result

    if not isinstance(parsed_args, dict):
        error_result = {"error": "Tool arguments must be a JSON object."}
        trace = {"tool_name": tool_name, "arguments": parsed_args, "output": error_result}
        return trace, error_result

    # Step 2: Make sure the tool name is in our approved allowlist
    if tool_name not in AVAILABLE_TOOLS:
        error_result = {"error": f"Unknown tool '{tool_name}' is not allowed."}
        trace = {"tool_name": tool_name, "arguments": parsed_args, "output": error_result}
        return trace, error_result

    # Step 3: Call the Python function with the validated dictionary arguments
    selected_function = AVAILABLE_TOOLS[tool_name]
    try:
        result = selected_function(**parsed_args)
    except TypeError as err:
        result = {"error": f"Wrong arguments for '{tool_name}': {err}"}
    except Exception as err:
        result = {"error": f"Tool '{tool_name}' failed: {err}"}

    # Record what happened so the Streamlit UI can show the tool, arguments, and output
    trace = {
        "tool_name": tool_name,
        "arguments": parsed_args,
        "output": result,
    }
    return trace, result


def run_chat_with_tools(client, model_name, api_messages, temperature):
    """
    Send messages + tool definitions to Groq.
    If the LLM asks to run a tool, execute it, send the result back, and get the final answer.
    Returns (final_text, tool_traces).
    """
    # Make a copy so we do not alter the caller's list directly
    messages = list(api_messages)
    tool_traces = []

    # Allow up to 5 tool-calling rounds so multi-step queries can finish cleanly
    for _ in range(5):
        response = client.chat.completions.create(
            model=model_name,
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
            temperature=temperature,
            max_completion_tokens=2048,
        )

        assistant_message = response.choices[0].message

        # Case A: The LLM answered directly without needing any tool
        if not assistant_message.tool_calls:
            final_text = (assistant_message.content or "").strip()
            return final_text, tool_traces

        # Case B: The LLM requested one or more tool calls
        # Save the assistant's tool request into the conversation before adding tool outputs
        tool_call_dicts = []
        for tc in assistant_message.tool_calls:
            tool_call_dicts.append(
                {
                    "id": tc.id,
                    "type": "function",
                    "function": {
                        "name": tc.function.name,
                        "arguments": tc.function.arguments or "{}",
                    },
                }
            )

        messages.append(
            {
                "role": "assistant",
                "content": assistant_message.content or "",
                "tool_calls": tool_call_dicts,
            }
        )

        # Execute every requested tool and send its output back with role="tool"
        for tc in assistant_message.tool_calls:
            trace, result = execute_tool_call(tc)
            tool_traces.append(trace)

            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tc.id,
                    "name": tc.function.name,
                    "content": json.dumps(result),
                }
            )

    return "Could not finish tool execution within the step limit.", tool_traces
