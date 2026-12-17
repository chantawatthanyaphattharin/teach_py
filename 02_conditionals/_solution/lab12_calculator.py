# เฉลย LAB 12 · เครื่องคิดเลขที่ไม่พัง
def calculate(a, op, b):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            return "cannot divide by zero"
        else:
            return a / b
    else:
        return "unknown operator"


a = float(input("First number: "))
op = input("Operator (+ - * /): ")
b = float(input("Second number: "))
print(calculate(a, op, b))
