from . import errors


class Operator:
    # fix: 0 - infix, 1 - prefix, 2 - postfix
    def __init__(self, symbol: str, priority: int, fix: int, function):
        self.symbol: str = symbol
        self.priority: int = priority
        self.fix: int = fix
        self.function = function


class OperatorsDictionary:
    def __init__(self):
        self._operators = {}

    def add(self, key: str, operator: Operator):
        self._operators[key] = operator

    def get_operator(self, key):
        return self._operators[key]

    def get_symbols(self):
        symbols = set()

        for operator in self._operators.values():
            symbols.add(operator.symbol)

        return symbols

    def get_key(self, symbol: str):
        keys = []

        for key in self._operators.keys():
            if self._operators[key].symbol == symbol:
                keys.append(key)

        return keys


def _division(x:float, y:float) -> float | None:
    try:
        return x / y
    except ZeroDivisionError:
        errors.division_by_zero()
    except OverflowError:
        errors.overflow_error()


def _power(x:float, y:float)-> float | None:
    try:
        result = x**y
        if isinstance(result, complex):
            errors.no_roots()
        else:
            return result
    except ZeroDivisionError:
        errors.division_by_zero()
    except OverflowError:
        errors.overflow_error()


def _modulus(x:float, y:float)-> float | None:
    try:
        return x % y
    except ZeroDivisionError:
        errors.division_by_zero()


def _factorial(x:float)-> float | None:
    if x.is_integer():
        if x >= 0:
            if x < 171:
                result = 1
                for num in range(1, int(x) + 1):
                    result *= num
                return float(result)
            else:
                errors.overflow_error()
            errors.overflow_error()
        else:
            errors.negative_factorial()
    else:
        errors.floating_factorial()


def _digit_sum(x: float) -> float:
    if x >= 0:
        text = format(x, '.15g').split('e')[0]
        return float(sum(int(digit) for digit in text if digit.isdigit()))
    else:
        errors.negative_digit_sum()


def get_operators_dictionary() -> OperatorsDictionary:
    operators = OperatorsDictionary()

    operators.add("ADD", Operator("+", 1, 0, lambda x, y: x + y))
    operators.add("SUB", Operator("-", 1, 0, lambda x, y: x - y))
    operators.add("UNR", Operator("-", 1, 1, lambda x: -x))
    operators.add("MUL", Operator("*", 2, 0, lambda x, y: x * y))
    operators.add("DIV", Operator("/", 2, 0, _division))
    operators.add("POW", Operator("^", 3, 0, _power))
    operators.add("MOD", Operator("%", 4, 0, _modulus))
    operators.add("MAX", Operator("$", 5, 0, lambda x, y: x if x >= y else y))
    operators.add("MIN", Operator("&", 5, 0, lambda x, y: x if x < y else y))
    operators.add("AVG", Operator("@", 5, 0, lambda x, y: (x + y) / 2))
    operators.add("NEG", Operator("~", 6, 1, lambda x: -x))
    operators.add("FCT", Operator("!", 6, 2, _factorial))
    operators.add("DGS", Operator("#", 6, 2, _digit_sum))
    operators.add("SGN", Operator("-", 7, 1, lambda x: -x))

    return operators
