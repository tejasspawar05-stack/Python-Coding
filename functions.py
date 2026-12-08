# Combined Functions Example

def greet(name="Guest"):
    """Function to greet a person."""
    print(f"Hello, {name}!")

def add(a, b):
    """Function to add two numbers."""
    return a + b

def sum_all(*args):
    """Function to sum all provided numbers."""
    return sum(args)

def print_info(**kwargs):
    """Function to print information about a person."""
    for key, value in kwargs.items():
        print(f"{key}: {value}")

# Function Calls

# Greeting
print("Greeting:")
greet()          # Output: Hello, Guest!
greet("Alice")  # Output: Hello, Alice!

# Adding numbers
print("\nAdding Numbers:")
result = add(5, 3)
print("Sum:", result)  # Output: Sum: 8

# Summing multiple numbers
print("\nSumming Multiple Numbers:")
print("Sum of all:", sum_all(1, 2, 3, 4, 5))  # Output: Sum of all: 15

# Printing information
print("\nPrinting Information:")
print_info(name="Alice", age=30, city="New York")

# Final message
print("\nFunction demonstration completed.")