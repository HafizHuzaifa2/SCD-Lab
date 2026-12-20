
import math

operators = ['+', '-', '*', '/', '%', '**', '//', 'sqrt', 'abs', 'log']


def safe_input():
    for attempt in range(3):
        try:
            value = input("Enter a positive integer: ")

            if value == "":
                raise ValueError("Input cannot be empty")

            num = int(value)

            if num < 0:
                raise ValueError("Negative numbers are not allowed")

            return num

        except ValueError as e:
            print("Error:", e)
            print("Attempts left:", 2 - attempt)

    raise ValueError("Maximum 3 attempts exceeded")


def safe_operator():
    for attempt in range(3):
        try:
            print("\nAvailable Operators:")

            for i in range(len(operators)):
                print(i, "=", operators[i])

            choice = input("Enter operator index (0-9): ")

            if choice == "":
                raise ValueError("Operator cannot be empty")

            index = int(choice)

            if index < 0 or index >= len(operators):
                raise ValueError("Invalid operator index")

            return operators[index]

        except ValueError as e:
            print("Error:", e)
            print("Attempts left:", 2 - attempt)

    raise ValueError("Maximum operator attempts exceeded")


def safe_calculate(x, y, operation):

    try:
        if x is None or y is None or operation is None:
            raise TypeError("Null values are not allowed")

        if operation == "":
            raise ValueError("Operator cannot be empty")

        index = operators.index(operation)

        if index == 0:
            result = x + y

        elif index == 1:
            result = x - y

        elif index == 2:
            result = x * y

        elif index == 3:
            if y == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            result = x / y

        elif index == 4:
            if y == 0:
                raise ZeroDivisionError("Cannot calculate modulus by zero")
            result = x % y

        elif index == 5:
            result = x ** y

        elif index == 6:
            if y == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            result = x // y

        elif index == 7:
            if x < 0:
                raise ValueError("Cannot take square root of negative number")
            result = math.sqrt(x)

        elif index == 8:
            result = abs(x)

        elif index == 9:
            if x <= 0:
                raise ValueError("Log requires a positive number")
            result = math.log(x)

        if result == float('inf') or result == float('-inf'):
            raise OverflowError("Numerical overflow")

        return result

    except ZeroDivisionError as e:
        return "Error: " + str(e)

    except ValueError as e:
        return "Error: " + str(e)

    except OverflowError:
        return "Error: Numerical overflow"

    except TypeError as e:
        return "Error: " + str(e)

    except Exception as e:
        raise Exception("Unexpected error occurred: " + str(e))



try:
    print("===== SAFE MATHEMATICAL LIBRARY =====")

    x = safe_input()
    y = safe_input()

    operation = safe_operator()

    answer = safe_calculate(x, y, operation)

    print("\nSelected Operator:", operation)
    print("Answer:", answer)

except ValueError as e:
    print("Program Error:", e)

except Exception as e:
    print("Unexpected Program Error:", e)

