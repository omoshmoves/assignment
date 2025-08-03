num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
op = input("Enter the operation (+, -, *, /): ")

if op == '/' and num2 == 0:
    print("Error: Division by zero.")
else:
    result = {
        '+': num1 + num2,
        '-': num1 - num2,
        '*': num1 * num2,
        '/': num1 / num2
    }.get(op)

    if result is not None:
        print(f"{num1} {op} {num2} = {result}")
    else:
        print("Invalid operation.")


