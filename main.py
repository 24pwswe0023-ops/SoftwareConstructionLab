def greet(name):
    """Return a greeting for the given name."""
    return f"Hello, {name}! Welcome to Software Construction Lab."


def add_numbers(a, b):
    """Return the sum of two numbers."""
    return a + b


def is_even(n):
    """Return True if n is even, otherwise False."""
    return n % 2 == 0


if __name__ == "__main__":
    print(greet("Adam"))
    print("2 + 3 =", add_numbers(2, 3))
    print("Is 10 even?", is_even(10))
