# n=int(input())
# y=n
# f=1
# while y>0:
#     f=f*y
#     y=y-1
# print(f)

# n=int(input())
# f=1
# for i in range(1,n+1):
#     f=f*i
# print(f)

def fact(n):
    if(n==0):
        return 1
    else:
        f=n*fact(n-1)
        return f
        
    
    
n=int(input())
factorial=fact(n)
print(factorial)