def add (a, b):
    return a + b
def sub (a, b):
    return a - b
def mul (a, b):
    return  a * b
def div (a, b):
    if(a == 0):
        return "Error: Division by zero is not allowed.";
    return a / b
while True:
    print("\n....Simple Calculator")
    num1 = int(input("Enter first number: "));
    num2 = int(input("Enter second number: "));
    op = input("Select Operation: ");
    if op == "+":
        print("Result:", add(num1, num2))
    elif op == "-":
        print("Result:", sub(num1, num2))
    elif op == "*":
        print("Result:", mul(num1, num2))
    elif op == "/":
        print("Result:", div(num1, num2))
    else:
        print("Invalid operation selected.")
    choice = input("Do you want to perform another calculation? (yes/no): ")
    if choice.lower() != "yes":
        print("Calculator closed.")
        break