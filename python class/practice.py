# # list1=[10,20,40,50]
# # list1.insert(2,30)
# # print(list1)
        
# # list=[1,2,5,6,9,3]
# # list.sort()
# # print(list)

# # # del list[2]
# # # print(list)
# # # del list
# # # print(list)
# # list=[1,2,3,4]
# # for i in range(1,10):
# #     list.append(i)

# # print(list)
# # list.reverse()
# # print(list)
# # name="rakshit"
# # # print(name[::-1])
# # c=name.count('k')
# # print(c)
# # i=name.index('r')
# # print(i)
# # m='z' in name
# # print(m)
# # str="hello"
# # print(str+" "+name)
# # list=[1,3,3,4,4,7,5,3,9,56]
# # print(min(list))
# # print(max(list))
# list1=[1,3,5,6]
# list2=list1
# print(list2)
# list1[2]=9
# print(list2)
# list3=list(list1)
# print(list3)
# list1[0]='apple'
# # print(list1)
# # print(list2)
# # print(list3)
# result=[i**2 for i in range(1,6)]
# print(result)
# result.insert(2,"hello")
# print(result)
# def avg(n1,n2,n3):
#     avg=(n1+n2+n3)/3.0
#     print(n1,n2,n3)
#     return avg
# result=avg(n3=8,n1=0,n2=6)
# print(result)
# 3 type of argument in python ie 
# positional(normal)
# keyword(assign parameter while calling fnctn with its name ie n1=3,n3=9,n2=8)
# default(assing while defining function)
# sumo=0
# sume=0
# r=0
# n=int(input())
# while n>0:
#     r=n%10
#     n=n//10
#     if(r%2==0):
#         sume=sume+r
#     else:
#         sumo=sumo+r
# print(sume,sumo)
# print(sume-sumo)
# a=0
# b=5
# c=10
# # print(b and b/a and c)
# print((a or b) and c)
# print(a and b or c)
# print(not a and b>c or c)
# a=4
# b=6
# c=2
# # a,b,c=b-c,a+c,a*b
# # print(a,b,c)
# # a,b=b-a,a+b
# # print(a,b)
# x=12
# y=4
# if x>10:
#     x=x-y
#     if x>5:
# #         y=y+3
# #     else:
# # #         x=x+2
# # # else:
# # #     y=y*2
# # # print(x,y)
# # # a=[]
# # # b=[0]
# # # c=[1,2]
# # # print(bool(a))
# # # print(bool(b))
# # # print(a or b and c)
# # # print(not b or c and a)
# # n=int(input())
# # for i in range(1,n+1):
# #     for j in range(1,i+1):
# #         if(i%2==0):
# #             print("*",end=" ")
# #         else:
# #             print(j,end=" ")
# # #     print()
# # price=[]


# # for i in range(1,6):
# #     p=float(input("enter price of item: "))
# #     price.append(p)
# # total_price=sum(price)
# # if(total_price>=1000):
# #     discounted_price=total_price-(total_price*0.1)
# # else:
# #     discounted_price=total_price
# # discount_amount=total_price-discounted_price
# # print("total amount=",total_price)
# # print("discount amount",discount_amount)
# # print("final amount=",discounted_price)
# reward_point=0
# spending=float(input("spending: "))
# membership_type=input("membership type: ")=="premium"
# promotion_period=(input("promotion period: "))=="yes"
# if(membership_type):
#     if(promotion_period):
#         if(spending>500):
#             reward_point=150
#         else:
#             reward_point=75
#     else:
# #         if(spending>500):
# #             reward_point=100
# #         else:
# #             reward_point=50
# # else:
# #     if(promotion_period):
# #         if(spending>500):
# #             reward_point=50
# #     else:
# #         if(spending>500):
# #             reward_point=25
# # print(reward_point)
# n=int(input())
# list1=[]
# for i in range(n):
#     temp=[]
#     for j in range(i+1):
#         if(j==0 or j==i):
#             temp.append(1)
#         else:
#             temp.append(list1[i-1][j-1]+list1[i-1][j])
#     list1.append(temp)
# for k in range(n):
#     for l in range(n-k-1):
#         print(" ",end="")
#     for h in range(k+1):
#         print(list1[k][h],end=" ")
#     print()
# product=lambda a,b:a*b
# # a=int(input())
# # b=int(input())
# # print(product(a,b))
# def func(*list1):
#     sum=0
#     for n in list1:
#         sum+=n
#     return sum
# s=func(23,4,4,2,42,54)
# print(s)

# def prime(n):
#     if n==1:
#         print("non prime")
#     elif n==2:
#         print("prime")
#     elif n>2:
#         l=0
#         for i in range(2,n):
#             if n%i==0:
#                 l=1
#         if l==1:
#             print("non prime")
#         else:
#             print("prime")
#     else:
#         raise ValueError
# # n=int(input())
# # try:
# #     prime(n)
# # except ValueError:
# #     print("please enter positive number only")
# def check_palindrome(s):
#     check=s[::-1]
#     if check==s:
#         print("palindrome")
#     else:
#         print("not a palindrome")
# s=input()
# check_palindrome(s)

# a=int(input())
# b=int(input())
# c=0
# c=a
# a=b
# b=c
# print(a,b)
# a=int(input())
# b=int(input())
# a=a+b
# b=a-b
# a=a-b

# print(a,b)

# def digit_sum(n):
#     r=0
#     sum_d=0
#     while n>0:
#         r=n%10
#         n=n//10
#         sum_d+=r
#     return sum_d
# n=int(input())
# print(digit_sum(n))


# def reverse(s):
#     rs=""
#     for i in s:
#         rs=i+rs
#     return rs
# s=input()
# # reverse_s=reverse(s)
# # if reverse_s==s:
# #     print("palindrome")
# # else:
# #     print("not a palindrome")
# print(reverse(s))