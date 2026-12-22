class CalculatorError(Exception):
    pass


def division_by_zero():
    raise CalculatorError("math error: division by zero")


def overflow_error():
    raise CalculatorError("math error: overflow, numbers too large")


def no_roots():
    raise CalculatorError("math error: no real roots")


def negative_factorial():
    raise CalculatorError("math error: factorial on a negative number")


def floating_factorial():
    raise CalculatorError("math error: factorial on a floating number")


def invalid_character(position: int, ch: str):
    raise CalculatorError(
        f"syntax error: Invalid character - {ch} at position - {position + 1}"
    )


def incomplete_float(position: int):
    raise CalculatorError(
        "syntax error: float number "
        f"at position - {position + 1}"
        "must have digits on both sides of the ."
    )


def missing_closing_parentheses():
    raise CalculatorError("syntax error: missing closing parentheses")


def missing_opening_parentheses():
    raise CalculatorError("syntax error: missing opening parentheses")


def missing_operand_left(position: int, operator: str):
    raise CalculatorError(
        f"syntax error: before {operator} "
        f"at position - {position} must come an operand"
    )


def missing_operand_right(position: int, operator: str):
    raise CalculatorError(
        f"syntax error: after {operator} "
        f"at position - {position} must come an operand"
    )


def empty_equation():
    raise CalculatorError("syntax error: no equation")


def empty_parentheses():
    raise CalculatorError("syntax error: empty parentheses")
