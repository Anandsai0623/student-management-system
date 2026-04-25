# Calculator Agent - provides basic calculator operations

def add(a, b):
    """Add two numbers"""
    return a + b

def subtract(a, b):
    """Subtract two numbers"""
    return a - b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b

def divide(a, b):
    """Divide two numbers"""
    if b != 0:
        return a / b
    return "Error: Division by zero"

# Calculator operations with print statements
print("=== Calculator Agent ===")
print(f"Addition: 10 + 20 = {add(10, 20)}")
print(f"Subtraction: 50 - 30 = {subtract(50, 30)}")
print(f"Multiplication: 5 * 7 = {multiply(5, 7)}")
print(f"Division: 100 / 4 = {divide(100, 4)}")
