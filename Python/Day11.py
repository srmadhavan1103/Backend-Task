
def display(a,b):
    print(a,b)
display(100,200)


def display(a=10,b=20):
    print(a,b)
display()


def dis(name,roll_no,mark):
    print(name,roll_no,mark)
dis(name="Maddy",roll_no=1,mark=520)


def display(*element):
    print(element)
display(10,20)


def display(**element):
    print(element)
display(name="Maddy",age=23)
display(name="Maddy",age=23,mark=520)



result= lambda a:a*10
result1=lambda a,b:a+b
print(result(20))
print(result1(20,30))



def fac(n):
    if n==1:
        return 1
    else:
        result=n* fac(n-1)
    return result
print(fac(5))
