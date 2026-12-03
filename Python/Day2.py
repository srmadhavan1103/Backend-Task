#Ladder if-elif-else
num=int(input("Enter the Number: "))
if num>0:
    print("Positive number")
elif num==0:
    print("Zero")
else:
    print("Negative number")

#Nested if-else
age=int(input("Enter your age: "))
if age>=18:
    print("Eligible to vote")
    if age>=60:
        print("Senior citizen")
    else:
        print("Not a Senior citizen")
else:
    print("Not Eligible to vote")

#Match Case
a=int(input("Enter the Number1: "))
b=int(input("Enter the Number2: "))
operator=input("Enter the operator: ")

match operator:
    case "+":
        print("Addition=",a+b)
    case "-":
        print("Subraction=",a-b)
    case "*":
        print("Multiplication=",a*b)
    case "/":
        print("Division=",a/b)
    case _:
        print("Invalid input")


