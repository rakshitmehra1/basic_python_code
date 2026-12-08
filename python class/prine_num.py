import math
n=int(input())
i=2
y=0
z=math.sqrt(n)
if(n==1):
    print(n," is not prime")
while i<z:
    if(n%i==0):
        print(n," is not prime")
        y=y+1
        break
    i=i+1
if(y==0):
    print(n," is prime")
