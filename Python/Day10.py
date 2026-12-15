#With parameter
def odd_even(n):
    if n%2==0:
        print("Even")
    else:
        print("Odd")
num=int(input("Enter the number: "))
odd_even(num)

#Without parameter
def odd_even1():
    n=int(input("Enter the number: "))
    if n%2==0:
        print("Even")
    else:
        print("Odd")
odd_even1()

#With parameter and return
def odd_even2(n):
    if n%2==0:
        return "Even"
    else:
        return "Odd"
num=int(input("Enter the number: "))
print(odd_even2(num))

#Without parameter and return
def odd_even3():
    n=int(input("Enter the number: "))
    if n%2==0:
        return "Even"
    else:
        return "Odd"
print(odd_even3())