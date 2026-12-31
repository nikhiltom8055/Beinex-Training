"""
calculator_tool.py
Holds the calculator Python function and its JSON schema for the LLM.
"""


def calculate(operation, a, b):
    """
    Perform basic math operations safely.

    Parameters:
    - operation: "add", "subtract", "multiply", or "divide"
    - a: first number
    - b: second number
    """
    # Check that 'a' and 'b' are real numbers (note: in Python, bool is a subclass of int)
    if isinstance(a, bool) or isinstance(b, bool):
        return {"error": "Inputs 'a' and 'b' must be numbers, not True/False."}
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        return {"error": "Inputs 'a' and 'b' must be valid numbers."}

    # Clean up the operation name (e.g., " Add " -> "add")
    op = str(operation).strip().lower()

    # Perform the matching math operation
    if op == "add":
        answer = a + b
    elif op == "subtract":
        answer = a - b
    elif op == "multiply":
        answer = a * b
    elif op == "divide":
        # Prevent division by zero
        if b == 0:
            return {"error": "Cannot divide by zero."}
        answer = a / b
    else:
        return {"error": f"Unsupported operation '{operation}'. Use add, subtract, multiply, or divide."}

    # Round floating-point results cleanly so answers look neat (e.g., 3.333333)
    if isinstance(answer, float):
        answer = round(answer, 6)

    # Return a clear dictionary that gets sent back to the LLM
    return {
        "operation": op,
        "a": a,
        "b": b,
        "result": answer,
    }


# Tool schema tells the LLM when and how to call the calculate() function
CALCULATOR_TOOL_SCHEMA = {
    "type": "function",
    "function": {
        "name": "calculate",
        "description": (
            "Perform basic arithmetic calculations (add, subtract, multiply, or divide) "
            "using two numbers."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "operation": {
                    "type": "string",
                    "enum": ["add", "subtract", "multiply", "divide"],
                    "description": "The math operation to perform.",
                },
                "a": {
                    "type": "number",
                    "description": "The first number.",
                },
                "b": {
                    "type": "number",
                    "description": "The second number.",
                },
            },
            "required": ["operation", "a", "b"],
        },
    },
}
