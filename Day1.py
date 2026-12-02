Year=int(input("Enter the year: "))
if (Year%4==0) and (Year%100!=0):
    print(Year ,"Is a leap year")
elif Year%400==0:
    print(Year ,"Is a leap year")
else:
    print(Year ,"Is not a leap year")