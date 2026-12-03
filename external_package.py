
# Import Colorama.
from colorama import Fore, Style, init

# Initialize Colorama.
init(autoreset=True)

# Print messages using different colors.
print(Fore.GREEN + "Success! Colorama is working.")

print(Fore.RED + "This is a red error message.")

print(Fore.BLUE + "This is a blue informational message.")

print(Style.BRIGHT + Fore.YELLOW + "Welcome to the Python Modules Lab!")