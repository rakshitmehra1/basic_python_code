# def fib(n):
#     if(n==1):
#         return 0
#     elif(n==2):
#         return 1
#     else:
#         f=fib(n-1)+fib(n-2)
#         return f
# n=int(input())
# if(n<=0):
#     print("invalid input")
# else:
#     f=fib(n)
#     print(f)

n=int(input())
a=0
b=1
if(n==1):
    print(a)
elif(n==2):
    print(b)
else:
    for i in range(3,n+1):
        c=a+b
        a=b
        b=c
    print(c)