# Advanced Calculator

A command-line calculator written in Python for the Omega 9 summary exercise. It reads a mathematical expression, checks it, and prints the result or a clear error message.

## Requirements

- Python 3.14
- pytest 9.1.1 (for the tests only)

## Project structure

The source files belong in a package named `calculater`, with the test file next to it:

```text
.
├── calculater/
│   ├── __init__.py
│   ├── main.py        # Input and output
│   ├── tokenizer.py   # Splits the text into numbers and symbols
│   ├── to_keys.py     # Maps symbols to operators and tells the minus types apart
│   ├── evaluator.py   # Computes the result (precedence climbing)
│   ├── operators.py   # Operator definitions and registry
│   └── errors.py      # CalculatorError and error messages
└── test_calculator.py
```

## Usage

Run from the project root:

```bash
python -m calculater.main
```

```text
Please enter an equation: 3! + 123#
3! + 123# = 12.0
```

## Operators

A higher priority is applied first. Binary operators of equal priority run from left to right.

| Symbol | Operation | Form | Priority |
|:------:|-----------|------|:--------:|
| `+` | Addition | `x + y` | 1 |
| `-` | Subtraction | `x - y` | 1 |
| `-` | Unary minus | `-x` | 1 |
| `*` | Multiplication | `x * y` | 2 |
| `/` | Division | `x / y` | 2 |
| `^` | Power | `x ^ y` | 3 |
| `%` | Modulo | `x % y` | 4 |
| `$` | Maximum | `x $ y` | 5 |
| `&` | Minimum | `x & y` | 5 |
| `@` | Average | `x @ y` | 5 |
| `~` | Negation | `~x` | 6 |
| `!` | Factorial | `x!` | 6 |
| `#` | Digit sum | `x#` | 6 |
| `-` | Sign minus | `-x` | 7 |

### The three kinds of minus

- **Subtraction** sits between two operands: `2 - 3` is `-1`.
- **Unary minus** opens an expression or parentheses, and applies after stronger operators: `-2^2` is `-4`.
- **Sign minus** follows another operator and sticks to its operand: `2 + -2^2` is `6`.

### Input rules

- Numbers are written as `5` or `5.25`. The forms `.5` and `5.` are invalid.
- Only round parentheses `()` are allowed.
- Spaces and tabs are ignored between tokens.
- `+` is binary only, so `+2` is invalid.
- `~` cannot directly follow another `~`.
- `!` accepts whole numbers from 0 to 170.
- `#` accepts non-negative numbers and reads up to 15 decimal places.

## Errors

Invalid input raises `CalculatorError`, with a message starting with `syntax error` or `math error`.

## Adding an operator

Register it in `get_operators_dictionary()` in `operators.py`:

```python
operators.add("SQR", Operator("?", 6, 2, lambda x: x * x))
```

The arguments are the symbol, the priority and the position (`0` infix, `1` prefix, `2` postfix), followed by the function. Symbols must be a single character.

## Tests

```bash
pip install pytest==9.1.1
python -m pytest test_calculator.py
```