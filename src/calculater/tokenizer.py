from . import errors


def tokenize(equation: str, symbols: set[str]) -> list[str | float]:
    tokens = []
    token = ""

    if not equation:
        errors.empty_equation()

    for position, ch in enumerate(equation):
        if ch in "0123456789" or (ch == "." and token and "." not in token):
            token += ch
        else:
            if token:
                if token[-1] in "0123456789":
                    tokens.append(float(token))
                else:
                    errors.incomplete_float(position)
                token = ""
            if ch in symbols or ch in ("(", ")"):
                tokens.append(ch)

            elif ch.isspace():
                pass
            else:
                errors.invalid_character(position, ch)

    if token:
        tokens.append(float(token)) if token[-1] != "." \
            else errors.incomplete_float(len(equation) - len(token))

    if not tokens:
        errors.empty_equation()

    return tokens
