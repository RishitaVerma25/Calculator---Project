# Project finished on 20/11/2025
print("---- Expression Calculator ----")
print("Type any mathematical expression (e.g., 5+3, 10-2, 6*4, 8/2)")
print("Type 'exit' to stop the program")

while True:
    expression = input("Enter expression: ")

    if expression.lower() == "exit":
        print("Calculator closed.")
        break

    try:
        result = eval(expression)
        print("Result:", result)

    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")

    except:
        print("Invalid expression! Please try again.")

