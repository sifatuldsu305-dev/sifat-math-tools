
"""
Sifat Math Tools
A simple Python mathematics library.
"""


def add(a, b):
    """Add two numbers."""
    return a + b


def subtract(a, b):
    """Subtract two numbers."""
    return a - b


def multiply(a, b):
    """Multiply two numbers."""
    return a * b


def divide(a, b):
    """Divide two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def is_even(number):
    """Check if a number is even."""
    return number % 2 == 0


def is_odd(number):
    """Check if a number is odd."""
    return number % 2 != 0
