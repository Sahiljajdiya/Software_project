# app.py
# Simple Python demo for JIRA–GitHub integration

def greet_user(name):
    """Return a greeting message."""
    return f"Hello, {name}! JIRA–GitHub integration is successful."

def add_numbers(a, b):
    """Return the sum of two numbers."""
    return a + b

if __name__ == "__main__":
    print(greet_user("Sahil"))
    result = add_numbers(10, 5)
    print(f"The sum of 10 and 5 is: {result}")
