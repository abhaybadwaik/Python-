try:
    raise RuntimeError("This is a generic runtime error!")
except RuntimeError as e:
    print(f"RuntimeError: {e}")

try:
    number = 5
    number.append(6)  # Integers don't have an append method
except AttributeError:
    print("AttributeError: 'int' object has no attribute 'append'")

try:
    print(value)  # 'value' is not defined
except NameError:
    print("NameError: 'value' is not defined!")

try:
    print(5 + 5 + (-65) + 556 + "jdfghidfshg")
except TypeError:
    print("@we can acept such cases okay")

try:
    my_dict = {"a": 1}
    print(my_dict['b'])
except KeyError:
    print('Key NOT FOOOndDDDDD')

try:
    numbers = [1, 2, 3]
    print(numbers[1])
except IndexError:
    print("Index out of range!")

try:
    x = 5 / 0
except ZeroDivisionError:
    print("Cannot divide by zero.")
finally:
    print("Execution completed.")

try:
    open("file.txt")
except FileNotFoundError:
    print("File not found!")

try:
    int("hello")  # Can't convert 'hello' to a number
except ValueError:
    print("Invalid value!")
