class CalculatorError(Exception):
    pass


def division_by_zero():
    return CalculatorError("math error: division by zero")


def overflow_error():
    return CalculatorError("math error: overflow, numbers too large")


def no_roots():
    return CalculatorError("math error: no real roots")


def negative_factorial():
    return CalculatorError("math error: factorial on a negative number")


def floating_factorial():
    return CalculatorError("math error: factorial on a floating number")


def invalid_character(position: int, ch: str):
    return CalculatorError(
        f"syntax error: Invalid character - {ch} at position - {position + 1}"
    )


def incomplete_float(position: int):
    return CalculatorError(
        "syntax error: float number "
        f"at position - {position + 1}"
        "must have digits on both sides of the ."
    )


def missing_closing_parentheses():
    return CalculatorError("syntax error: missing closing parentheses")


def missing_opening_parentheses():
    return CalculatorError("syntax error: missing opening parentheses")


def missing_operand_left(position: int, operator: str):
    return CalculatorError(
        f"syntax error: before {operator} "
        f"at position - {position} must come an operand"
    )


def missing_operand_right(position: int, operator: str):
    return CalculatorError(
        f"syntax error: after {operator} "
        f"at position - {position} must come an operand"
    )
