# def count(n):
    
#     y=n
#     c=0
#     while y>0:
        
#         c=c+1
#         y=y//10
#     return c
# def arm(n):
#     d=0
#     r=0
#     c=count(n)
#     while n>0:
#         r=n%10
#         d=d+(r**c)
#         n=n//10
#     return d
        

# n=int(input()
# a=arm(n)
# if(a==n):
#     print("armstrong")
# else:
#     print("not armstrong")

n=int(input())
y=n
r=0
d=0
c=0
e=n
# while y>0:
#     y=y//10
#     c=c+1
c=len(str(n))
while e>0:
    r=e%10
    d=d+(r**c)
    e=e//10
if(d==n):
    print("armstrong") 
else:
    print("not")
print(c)
print(d)
