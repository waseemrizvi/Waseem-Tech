print("====== PYTHON CALCULATOR======")

num1 = float(input("Enter first number:"))
num2 = float(input("Enter second number:"))

print("/nSelect operations:")
print("+ for addition")
print("- for subtraction")
print("* for multiplication")
print("/ for division")
print("% modulos")

choice =input("select Operator: ")

if choice == "+":
    result = num1 + num2
    print("Answer", result)
elif choice == "-":
    result = num1 - num2
    print("Answer", result)
elif choice == "*":
    result = num1 * num2
    print("Answer", result)
elif choice == "/":
    if num2 != "0":
        result = num1 / num2
        print("Answer", result)
    else:
        print("Cannot diveded by zero!")
else:
    print("Invaild Operators!")