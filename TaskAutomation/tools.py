def summarize(text):
    return f"Summary : {text[:50]}..."


def calculate(expression):
    try:
        eval(expression)
    except ValueError:
        return "Invalid expression"
    else:
        return f"Result: {eval(expression)}"


def uppercase(text):
    return text.upper()
