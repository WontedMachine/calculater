import pytest

from calculater.errors import CalculatorError
from calculater.evaluator import evaluate
from calculater.operators import get_operators_dictionary
from calculater.to_keys import tokens_to_keys
from calculater.tokenizer import tokenize


def calculate(expression):
    operators = get_operators_dictionary()
    tokens = tokenize(expression, operators.get_symbols())
    return evaluate(tokens_to_keys(tokens, operators), operators)


@pytest.mark.parametrize("expression, expected", [
    ("7/2", 3.5),
    ("10%3", 1),
    ("7$2", 7),
    ("7&2", 2),
    ("0!", 1),
    ("5+3*2", 11),
    ("2^3^2", 64),
    ("2*8/4", 4),
    ("7@3!", 6.5),
    ("-2^2", -4),
    ("--2^2", 4),
    ("(-2^2)", -4),
    ("-3!", -6),
    ("-5-3*5", -20),
    ("2-3", -1),
    ("2--3", 5),
    ("2---3", -1),
    ("2+---3", -1),
    ("2^-3", 0.125),
    ("2+-2^2", 6),
    ("2*-(3+4)", -14),
    ("2--(3+4)", 9),
    ("~-3", 3),
    ("~-3!", 6),
    ("~3-~2", -1),
    ("((((5))))", 5),
    ("1.5+2.25", 3.75),
    (" \t2 +\t3 ", 5),
    ("99#", 18),
    ("99##", 9),
    ("2.3#", 5),
    ("0.00001#", 1),
    ("-123#", -6),
    ("2^23#", 32),
    ("4!#", 6),
    ("~12#", "math error"),
    ("2*-3#", "math error"),
    ("#5", "syntax error"),

    ("(99# + 2^3) * 2 - 12#", 49),
    ("2+--(3+4) * 2^2 - 6/3", 28),
    ("((2+3)*4) - (6/2) + 5^2", 42),
    ("10+2*(3+4) - (8%3)^2", 20),
    ("2 + (-2)^2 * (3 + 1)", 18),
    ("-(3 + 4) * 2 + 10 $ 3 ^ 2", 86),
    ("(5! / (4 * 3)) ^ 2 - 1", 99),
    ("100 % 7 ^ 2 + (8 @ 4) * 3", 22),
    ("~-(2 + 3) * 4 - -6 / 2", 23),
    ("((7 & 9) $ (3 @ 5)) * 2!", 14),
    ("2 ^ (1 + 2) ^ 2 - (10 / 4)", 61.5),
    ("-2 ^ 2 + 3 * (4 - 6) ^ 3", -28),
    ("15 - 3 - 2 - 1 + 100 / 10 / 5", 11),
    ("3! ! / (2 ^ 3 * 10) + 0.5", 9.5),
    ("4 * -(2 - 5) + 7 @ (1 + 2)", 17),
    ("20 / (2 + 3) ^ 2 * (~-5 $ 1)", 4),
    ("(2 + 3 @ 7) * (9 & 4 % 3)", 7),
    ("---(8 - 3 * 4) + 2 ^ --2", 8),
    ("\t( 1.5 * 4 )\t+ ( 9 % 4 ) ! - -1", 8),
    ("((2 ^ -1) + (3 - 2.5)) * 10 $ 2", 10),

    ("2/0", "math error"),
    ("5%0", "math error"),
    ("0^-1", "math error"),
    ("(-3)!", "math error"),
    ("2--3!", "math error"),
    ("~3!", "math error"),
    ("1.5!", "math error"),
    ("171!", "math error"),
    ("10^400", "math error"),
    ("(-8)^0.5", "math error"),

    ("", "syntax error"),
    (" \t ", "syntax error"),
    ("abc", "syntax error"),
    ("+2", "syntax error"),
    ("2++2", "syntax error"),
    ("-~3", "syntax error"),
    ("~~3", "syntax error"),
    ("4~@3", "syntax error"),
    ("2^*3", "syntax error"),
    ("()", "syntax error"),
    ("2+[3]", "syntax error"),
    ("2+", "syntax error"),
    ("!3", "syntax error"),
    ("-", "syntax error"),
    ("2 3", "syntax error"),
    ("2(3)", "syntax error"),
    ("(2", "syntax error"),
    ("2)", "syntax error"),
    (")2(", "syntax error"),
    (".5", "syntax error"),
    ("5.", "syntax error"),
    ("5.+1", "syntax error"),
    ("1.2.3", "syntax error"),
])
def test_calculate(expression, expected):
    if isinstance(expected, str):
        with pytest.raises(CalculatorError, match=expected):
            calculate(expression)
    else:
        assert calculate(expression) == pytest.approx(expected)
