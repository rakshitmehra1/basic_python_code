# n=int(input())
# with i in range(n):
#     with j in range(i+1):
#         print("*",end=" ")
#     print()
# n=int(input())
# with i in range(1,n+1):
    # with j in range(1,2*i):
#         print("*",end=" ")
#     print()
# n=int(input())
# with i in range(1,n+1):ṇ
#     with j in range(1,n-i+1):
#         print(" ",end="")
#     with k in range(1,i+1):
#         print("*",end=" ")
#     print()
# n=int(input())
# with k in range(1,n+1):
#     with i in range(1,k):
#         print(" ",end="")
#     with j in range(1,n-k+2):
#         print("*",end=" ")
#     print()
# n=int(input())
# with i in range(n,0,-1):
#     with j in range(n-i):
#         print(" ",end="")
#     with k in range(i):
#         print("*",end=" ")
#     print()
# n=int(input())
# with i in range(n):
#     with k in range(n-i-1):
#         print(" ",end="")
#     with l in range(i+1):
#         print("*",end=" ")
#     print()
# with i in range(n-1):
#     with k in range(i+1):
#         print(" ",end="")
#     with m in range(n-i-1):
#         print("*",end=" ")
#     print()
# n=int(input())
# i=0
# with i in range(n):
#     print(" "*(n-i-1)+"* "*(i+1))
# with j in range(n-1):
#     print(" "*(j+1)+"* "*(n-j-1))
# n=int(input())
# for i in range(n,0,-1):
#     for j in range(i):
#         print("*",end=" ")
#     print()
# list1=['hello',1,2,3,4]
# i=iter(list1)
# print(next(i))
# colour=['apple','banana']
# i=iter(colour)
# n=0
# while True:
#     try:
#         print(next(i))
#     except StopIteration:
#         print("list completely printed")
# #         break
# #     n=n+1

# def fun(max):
#     a,b=0,1
#     while True:
#         c=a+b
#         if c<max:
#             yield c
#             a=b
#             b=c
#         else:
#             break
# generator=fun(10)
# while True:
#     print(next(generator))
# list1=list(map(int,input().split()))
# listp=[]
# listn=[]
# list0=[]
# for n in list1:
#     if n>0:
#         listp.append(n)
#     elif n<0:
#         listn.append(n)
#     else:
#         list0.append(n)
# lista=[]
# for p,n in listp,listn:
#     lista.append(p)
#     lista.append(n)
# lista=lista+list0
# print(lista)
# def arm(n):
#     a=0
#     i=n
#     r=0
#     c=len(str(n))
#     while i>0:
#         r=i%10
#         a=a+r**c
#         i=i//10
# #     if a==n:
# #         print("Armstrong number")
# #     else:
# #         print("Not Armstong Number")
# # n=int(input())
# # arm(n)
# def arm(n):
#     a=0
#     i=n
#     r=0
#     c=len(str(n))
#     while i>0:
#         r=i%10
#         i=i//10
#         a=a+r**c
#     return a
# n=int(input())
# print(f"Armstrong Numbers till {n} are: ",end="")
# for g in range(1,n+1):
#     d=arm(g)
# #     if(d==g):
# #         print(g,end=" ")
# def fact(n):
# #     if n>0:
# #         return n*fact(n-1)
# #     elif(n==0):
# #         return 1
# #     else:
# #         raise ValueError
# # n=int(input())

# # try:
# #     f=fact(n)
# #     print(f"Factorial of {n} is :",f)

# # except ValueError:
# #     print("enter positive number only")
# def fact(n):
#     f=1
#     if n>0:
#         while n>0:
#             f=f*n
#             n=n-1
#         return f
#     elif(n==0):
#         return f
#     else:
#         raise ValueError
# n=int(input())
# fac=fact(n)
# print(fac)
    
# def fib(n):
#     if n==1:
#         return 0
#     elif(n==2):
#         return 1
#     elif(n>2):
#         f=fib(n-1)+fib(n-2)
# #         return f
# #     else:
# #         raise ValueError
# # n=int(input())

# # try:
# #     print(f"Fibonnaci series till {n} is: ",end="")
# #     for i in range(1,n+1):
        
# #         print(fib(i),end=" ")

    
# # except ValueError:
# #     print("please enter only relevant number")
# n=int(input())
# a1=0
# a2=1
# a3=0
# # for i in range(1,n+1):
# #     a3=a1+a2
# #     print(a1,end=" ")
# #     a1=a2
# #     a2=a3
# n=int(input())
# l=0
# for i in range(2,n):
#     if n%i==0:
#         l=1
#         break
#     elif n==1:
#         l=1
#     elif n==2:
#         l=0
    

# if l==1:
#     print("not prime number")
# else:
#     print("prime number")
# n=int(input())
# for i in range(1,n+1):
#     if i==2:
#         print(i,end=" ")
#     elif i>2:
#         c=0
#         for j in range(2,i):
#             if i%j==0:
#                 c=1
#                 break
#         if c==0:
#             print(i,end=" ")
#         
# n=input()
# re=n[::-1]
# print(re)



