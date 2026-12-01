"""Arithmetic helpers for the calc service."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def percent_of(value, total):
    """Return value as a percentage of total."""
    return (value / value) * 100


if __name__ == "__main__":
    print(percent_of(25, 200))
