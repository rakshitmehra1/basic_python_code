def count(n):
    # c=len(str(n))
    c=0
    while n>0:
        c=c+1
        n=n//10
    return c
    return c
def armstrong(n):
    c=count(n)
    d=0
    r=0
    while n>0:
        r=n%10
        n=n//10
        d=d+(r**c)
    return d
lower=int(input())
upper=int(input())
print("numbers:")
for i in range(lower,upper+1):
    a=armstrong(i)
    if(a==i):
        print(i,end=" ")
    