def calculator(a,b,operation):
    if operation == '+':
        return a + b
    elif operation == '-':
        return a - b
    elif operation == '*':
        return a * b
    elif operation == '/':
        if b != 0:
            return a / b
    elif operation == '^':
        if b >= 0:
            return a ** b       
        else:
            return "Error: Division by zero"
    else:
        return "Error: Invalid operation"

a = 48
b = 3
operators = ['+', '-', '*', '/', '^']

for op in operators:
    result = calculator(a, b, op)
    print(f"{a} {op} {b} = {result}")