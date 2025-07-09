def main():
    expression = input("Expression: ")
    x, operator, y = expression.split()

    x = float(x)
    y = float(y)

    if operator == "+":
        result = x + y
    elif operator == "-":
        result = x - y
    elif operator == "*":
        result = x * y
    elif operator == "/":
        result = x / y
    else:
        print("Unknown operator")
        return

    print(f"{result:.1f}")

main()
