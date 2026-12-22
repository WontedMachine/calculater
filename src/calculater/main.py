from .errors import CalculatorError
from .operators import get_operators_dictionary
from .tokenizer import tokenize
from .to_keys import tokens_to_keys
from .evaluator import evaluate


def main():
    equation = input("Please enter an equation: ")
    equation = equation.strip()
    operators = get_operators_dictionary()

    try:
        tokens = tokenize(equation, operators.get_symbols())
        tokens = tokens_to_keys(tokens, operators)
        result = evaluate(tokens, operators)

        print(f"{equation} = {result}")
    except CalculatorError as e:
        print(e)


if __name__ == "__main__":
    main()
