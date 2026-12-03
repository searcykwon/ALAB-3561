import math

# Function that returns a greeting.
def greet(name):
    return f"Hello, {name}! Welcome to Python!"

# Function that calculates the factorial of a number.
def factorial(n):

    # Factorial is only defined for non-negative integers.
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")

    return math.factorial(n)