# Task 1: Using Built-in Modules

# Import the required Python modules.
import math
import random
import platform

# Generate a random integer between 1 and 100.
random_number = random.randint(1, 100)

# Calculate the square root and round it down.
square_root = math.sqrt(random_number)
floored_sqrt = math.floor(square_root)

# Retrieve operating system and Python version information.
operating_system = platform.system()
python_version = platform.python_version()

# Display the results.
print("Random Number:", random_number)
print("Square Root:", square_root)
print("Square Root (floored):", floored_sqrt)
print("Operating System:", operating_system)
print("Python Version:", python_version)