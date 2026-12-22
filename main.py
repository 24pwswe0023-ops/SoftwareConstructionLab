def greet(name):
    """Return a greeting for the given name."""
    return f"Hello, {name}! Welcome to Software Construction Lab."


def add_numbers(a, b):
    """Return the sum of two numbers."""
    return a + b


if __name__ == "__main__":
    print(greet("Adam"))
    print("2 + 3 =", add_numbers(2, 3))
