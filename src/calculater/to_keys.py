from . import errors
from .operators import OperatorsDictionary


def tokens_to_keys(
    tokens: list[str | float], operators: OperatorsDictionary
) -> list[str | float]:
    parentheses_counter = 0

    for pos, token in enumerate(tokens):
        if token == "(":
            parentheses_counter += 1
        elif token == ")":
            if parentheses_counter <= 0:
                errors.missing_opening_parentheses()
            if tokens[pos - 1] == "(":
                errors.empty_parentheses()
            parentheses_counter -= 1

        if token == "~" and pos > 0 and tokens[pos - 1] in ("UNR", "SGN", "NEG"):
            errors.expected_operand(pos + 1)

        if not isinstance(token, float):
            if token == "-":
                _resolve_minus(tokens, operators, pos)
            else:
                if token not in ("(", ")"):
                    tokens[pos] = operators.get_key(token)[0]

    if parentheses_counter != 0:
        errors.missing_closing_parentheses() if parentheses_counter > 0\
            else errors.missing_opening_parentheses()
    return tokens


def _resolve_minus(tokens, operators: OperatorsDictionary, pos: int):
    if pos == 0 or tokens[pos - 1] in ("UNR", "("):
        tokens[pos] = "UNR"
    elif _ends_operation(tokens[pos - 1], operators):
        tokens[pos] = "SUB"
    else:
        tokens[pos] = "SGN"


def _ends_operation(prev: str | float, operators: OperatorsDictionary) -> bool:
    return (
        (isinstance(prev, float))
        or (prev == ")")
        or (operators.get_operator(prev).fix == 2)
    )
