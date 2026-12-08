lower=int(input())
upper=int(input())
print("number: ",end="")
for n in range(lower,upper+1):
    i=2
    y=0
    if(n>1):
        while i<n:
            if(n%i==0):
                y=y+1
                break
            i=i+1
        if(y==0):
            print(n,end=" ")