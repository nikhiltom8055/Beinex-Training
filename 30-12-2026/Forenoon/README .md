# LLM Function Calling with Groq and Python

This folder contains beginner-friendly study notes and a hands-on Jupyter notebook about **function calling (tool use) in Large Language Models** using Groq and Python.

## Files

- `llm_function_calling_groq.ipynb` – Concepts, examples, code walkthrough, a Groq calculator demo, and a practical assignment.
- `README.md` – Setup instructions and a short overview.

## Topics covered

1. Introduction to function calling in LLMs
2. Tool definitions and JSON parameter schemas
3. How an LLM selects tools and generates arguments
4. Executing Python functions based on LLM responses
5. Passing tool results back to the LLM
6. Handling invalid arguments and execution errors
7. Building a simple AI calculator with Groq

## Requirements

- Python 3.9 or later
- A Groq API key
- Jupyter Notebook or JupyterLab

Install dependencies:

```bash
pip install groq python-dotenv notebook
```

## Setup

1. Open the project folder.
2. Create a `.env` file.
3. Add your API key:

```env
GROQ_API_KEY=your_groq_api_key
```

4. Start Jupyter:

```bash
jupyter notebook
```

5. Open `llm_function_calling_groq.ipynb`.
6. Run the cells in order.



## Learning references

- [Groq – Introduction to Tool Use](https://console.groq.com/docs/tool-use/overview)
- [Groq – Function Calling with Python Examples](https://console.groq.com/docs/tool-use/local-tool-calling)
