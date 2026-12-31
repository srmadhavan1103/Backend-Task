class AgeError(Exception):
    pass
try:
    age=int(input("Enter your age:"))
    if age<18:
        raise AgeError("Age must be at least 18")
    print("Eligible to vote")
except AgeError as e:
    print("custom error:",e)
except ValueError:
    print("Enter the valid number")
finally:
    print("Completed")