#prime number
a=int(input())
b=int(input())
for i in range(a,b):
    if i>1:
        for j in range(2,int(i**0.5)+1):
            if i%j==0:
                break
        else:
            print(i,end=" ")

#1 11 111 1111 11111 111111
result=1
c=1
while result<=111111:
    print(result,end=" ")
    result+=10**c
    c+=1
