"""
ui_helper.py
Small helper functions that format and render assistant replies in Streamlit,
including tool usage details and validated JSON blocks.
"""

import streamlit as st  # Used to render markdown, badges, expanders, and JSON


def display_assistant_message(message):
    """
    Display an assistant reply in chat:
    1. Show which tool(s) were used and expandable arguments/outputs (if any).
    2. Show the assistant's final Markdown response.
    3. Show validated JSON inside an expander (for Structured/Resume modes).
    """
    # 1) Show tool usage badge + expandable arguments and outputs if tools ran
    tool_traces = message.get("tool_traces") or []
    if tool_traces:
        tool_names = []
        for trace in tool_traces:
            if trace["tool_name"] not in tool_names:
                tool_names.append(trace["tool_name"])

        st.info(f"**Tool Used:** `{'`, `'.join(tool_names)}`")

        with st.expander("View Tool Arguments & Output"):
            for index, trace in enumerate(tool_traces, start=1):
                st.markdown(f"**Call {index}: `{trace['tool_name']}`**")
                st.caption("Function Arguments:")
                st.json(trace["arguments"])
                st.caption("Tool Output:")
                st.json(trace["output"])

    # 2) Show the main response text
    st.markdown(message["content"])

    # 3) Show validated JSON in structured/resume modes
    if message.get("structured") is not None:
        with st.expander("View Validated JSON"):
            st.json(message["structured"])
