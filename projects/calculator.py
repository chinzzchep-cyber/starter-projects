def add(a, b):
    """Return the sum of two numbers."""
    return a + b


if __name__ == "__main__":
    try:
        first = float(input("Enter the first number: "))
        second = float(input("Enter the second number: "))
        print(f"Result: {add(first, second)}")
    except ValueError:
        print("Please enter valid numbers.")
