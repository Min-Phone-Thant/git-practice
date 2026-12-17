def add(a, b):
    return a + b


def substract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot be divided by zero")
    else:
        return a / b


fruits = ["Apple", "Banana", "Mango"]
animals = ["Hippo", "Elephant"]
countries = ["Denmark, UK"]
