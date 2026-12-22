from . import errors
from .operators import OperatorsDictionary


tokens: list[str | float] = []
operators: OperatorsDictionary = OperatorsDictionary()
position: int = 0


def evaluate(
    items: list[str | float],operators_dictionary: OperatorsDictionary
) -> float:
    global tokens, operators, position
    tokens = items
    operators = operators_dictionary
    position = 0

    try:
        return _equation(0)
    except RecursionError:
        errors.recursion_too_deep()


def _equation(min_priority: int) -> float:
    global position

    value = _operand()

    while _can_evaluate(min_priority):
        operator = operators.get_operator(tokens[position])
        position += 1

        if operator.fix == 1:
            errors.missing_operation_left(position - 1, operator.symbol)
        elif operator.fix == 2:  # postfix
            if isinstance(value, float):
                value = operator.function(value)
            else:
                errors.missing_operand_left(position, operator.symbol)
        else:
            right_value = _equation(operator.priority + 1)
            if isinstance(right_value, float):
                value = operator.function(value, right_value)
            else:
                errors.missing_operand_right(position, operator.symbol)

    return value


def _operand() -> float|str:
    global position, operators

    if position >= len(tokens):
        errors.expected_operand(position + 1)

    token = tokens[position]
    position += 1

    if isinstance(token, float):
        return token

    if token == "(":
        result = _equation(0)
        position += 1
        return result

    if token == ")" or operators.get_operator(token).fix != 1:
        errors.expected_operand(position)

    operator = operators.get_operator(token)
    if position >= len(tokens):
        errors.missing_operands(position - 1, operator.symbol)
    operand = _equation(operator.priority + 1)
    if isinstance(operand, float):
        return operator.function(operand)
    else:
        errors.missing_operand_right(position, operator.symbol)


def _can_evaluate(min_priority: int) -> bool:
    global position

    if position >= len(tokens) or tokens[position] == ")":
        return False
    elif tokens[position] == "(" or isinstance(tokens[position], float):
        errors.missing_operation_left(position, tokens[position])
    return operators.get_operator(tokens[position]).priority >= min_priority
