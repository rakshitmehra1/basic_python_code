# # absolutefunction
# n=float(input())
# print(abs(n))
# round function
# n=float(input())
# print(round(n,3))
# ciel function give next higher integer
# import math
# n=float(input())

# floor funtion give previous lower integer
# s=math.floor(n)
# print(s)
# sum=lambda n,m:m+n
# n=int(input()) 
# m=int(input())
# print(sum(m,n))
# def sum(a,b=9):
#     return b-a
# print(sum(78,78))
# a=int(input())
# print(abs(a))

# a=float(input())
# print(round(a,3))
# import math
# a=float(input())
# print(math.ceil(a))
# print(math.floor(a))
# print(math.trunc(a))
# import math
# a=math.e**4
# b=math.exp(4)
# print(a)
# print(b)
# n=int(input())
# list=[]
# print("enter list element: ")
# while n>0:
#     a=int(input())
#     list.append(a)
#     n=n-1
# print(list)
# print("max",max(list))
# print("min",min(list))
# import math
# n=float(input())
# pr"int(math.pow(2,n))
# str="Hello how are you"
# print(str.capitalize())
# print(str.count('o'))
# str="hello rakshit"
# list1=list(str.split(' '))
# print(list1)

# str="hello,rakshit,how,are you"
# l=str.split(',')
# print(l)
# print(str.title())k
# str="HELLo HOW ARE YOU"
# print(str.lower())
# print(str.islower())
# str="hello how are you"
# print(str.upper())
# print(str.islower())
# str="hello how are you"
# str1=str.upper()
# print(str1)
# print(str1.isupper())
# print(str1.islower())
# str="HELO how arE YOU"
# print(str.swapcase())
# str="hello how are you...."
# s=str.replace('you','rakshit')
# print(s)
# print(str.replace('o','e'))
# str="1234567890"
# print(str.isdigit())
# str="aoixjwouciomuoio"
# print(str.isalpha())
# str="hello how are you"
# print(str.strip('hello'))
# import math
# help(math)  tell about which function are defined in math moduke
# import factorial_funct
# f=factorial_funct.fac(7)
# print(f)
# n=int(input())
# m=int(input())

# try:
#     d=m/n
#     print(m)
# except:
#     print("divison by zero error handeled")
# print("hello rakshit")
# b=56
# d=67
# sum=b+d
# print(sum)
# help(enumerate)
# list=['hello','rakshit','how','are','you']  
    
# for i,j in enumerate(list):
#     print(i,j)

# n=int(input())
# list1=[]
# while n>0:
#     d=n%10
#     n=n//10
#     list1.append(d)

# for i in list1:
#     print(i,end="")
# def perfect(n):
#     s=0
#     list1=[]
#     for i in range(1,n):
#         if n%i==0:
#             s=s+i
#             list1.append(i)
#     if s==n:
#         print("perfect number")
#     else:
#         print("not perfect")
#     print(list1)
# # n=int(input())
# # perfect(n)

# # def prime(n):
# #     if n
# def prime(n):
#     if n==1:
#         return "not prime"
#     elif n==2:
#         return "prime"
#     elif n>2:
#         c=0
#         for i in range(2,n):
#             if n%i==0:
#                 c=1
#                 break

#         if c==1:
#             return "not prime"
#         else:
#             return "prime"
# def palindrome(n):
#     reverse_s=n[::-1]
#     if reverse_s==n:
#         return "palindrome"
#     else:
#         return "not a palindrome"
# n=int(input())
# result1=prime(n)
# if result1=="prime":
#     palindrome_prime=palindrome(str(n))
#     if palindrome_prime=="palindrome":
#         print("number is palindrome prime")
#     else:
#         print("number is prime but not a palindrome")
# else:
#     palindrome_num=palindrome(str(n))
#     if palindrome_num=="palindrome":
#         print("not prime but palindrome")
#     else:
#         print("not prime and also not paindrome")

# str=input()
# cv=0
# cc=0

# for i in str:
#     if i in ['a','e','i','o','u','A','E','I','O','U']:
#         cv+=1
# print("vowel:",cv)
# list1=input().split()
# for i in list1:
#     d=int(i,2)
#     print(d,end=" ")
# list1=input().split()
# for i in list1:
#     print(bin(int(i)))
# list1=list(range(1,6))
# print(list1)
# list1=[1,2,3,4,5]
# list2=[9,9,9]
# list1.extend("10")
# print(list1)
# text=input()
# for i in range(len(text)):
#     for j in range(i+1):
#         print(text[j],end=" ")
#     print()
   