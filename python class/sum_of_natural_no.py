# def sum(n):
#     if(n>0):
#         s=0
#         s=n+sum(n-1)
#         return s
#     else:
#         return 0
# n=int(input())
# sum=sum(n)
# print(sum)

n=int(input())
sum=0
for i in range(1,n):
    sum=sum+i
print(sum) 
