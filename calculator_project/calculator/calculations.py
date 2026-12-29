import math


def _number(data, key):
    value = data.get(key)
    if isinstance(value, bool):
        raise ValueError(f"{key} must be a finite number")
    try:
        number = float(value)
    except (TypeError, ValueError, OverflowError):
        raise ValueError(f"{key} must be a finite number") from None
    if not math.isfinite(number):
        raise ValueError(f"{key} must be a finite number")
    return number


def calculate_result(data):
    """Calculate from a JSON object, rejecting invalid or non-finite values."""
    if not isinstance(data, dict):
        raise ValueError("Request body must be a JSON object")

    num1 = _number(data, "num1")
    num2 = _number(data, "num2")
    operation = data.get("operation")

    if operation == "add":
        result = num1 + num2
    elif operation == "subtract":
        result = num1 - num2
    elif operation == "multiply":
        result = num1 * num2
    elif operation == "divide":
        if num2 == 0:
            raise ValueError("Cannot divide by zero")
        result = num1 / num2
    else:
        raise ValueError("Invalid operation")

    if not math.isfinite(result):
        raise ValueError("Result is not a finite number")
    return result
