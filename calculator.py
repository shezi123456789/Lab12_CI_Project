def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    """Return the product of a and b."""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Inputs must be numbers")
    return a * b