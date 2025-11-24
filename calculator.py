
#first number
num1=int(input("Enter first number: "))
#second number
num2=int(input("Enter second number: "))

#operation
operation=input("Enter operation (+, -, *, /, %): ")

if operation=='+':
    result=num1+num2
    print(f"The result of {num1} + {num2} is: {result}")

elif operation=='-':
    result=num1-num2
    print(f"The result of {num1} - {num2} is: {result}")

elif operation=='*':
    result=num1*num2
    print(f"The result of {num1} * {num2} is: {result}")

elif operation=='/':
    if num2!=0:
        result=num1/num2
        print(f"The result of {num1} / {num2} is: {result}")
    else:
        print("Error: Division error.")

elif operation=='%':
    result=num1%num2
    print(f"The result of {num1} % {num2} is: {result}")

else:
    print("Invalid operation. Please enter one of +, -, *, /, %.")