import math

number = 5 # Example number

try:
    result = math.factorial(number)
    print(f"The factorial of {number} is {result}")
except ValueError as e:
    print(f"Error: {e}") # Factorial is not defined for negative or non-integer numbers.
    print("nisha")