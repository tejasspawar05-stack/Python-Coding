# Exception Handling Example

def divide_numbers(num1, num2):
    """Function to divide two numbers."""
    try:
        result = num1 / num2
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    except TypeError:
        print("Error: Please provide numbers.")
    else:
        print(f"The result of {num1} divided by {num2} is {result}.")
    finally:
        print("Execution of divide_numbers() completed.")

# Function Calls
print("Dividing 10 by 2:")
divide_numbers(10, 2)  # Valid division

print("\nDividing 10 by 0:")
divide_numbers(10, 0)  # Division by zero

print("\nDividing 10 by 'a':")
divide_numbers(10, 'a') # Invalid type