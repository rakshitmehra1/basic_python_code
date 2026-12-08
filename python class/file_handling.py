# f=open('text.txt','w')
# content=input("enter content: ")
# f.write(content)
# f.close()
# f=open('text.txt','a')
# # f.write(' content adding 1234567890')
# # # f.close()
# # f=open('text.txt','w+')
# # print(f.read())
# # f.write('hello')

# # f.close()
# try:
#     f=open('C:/Users/HP/Documents/rakshit.txt','a')
#     f.write("hello everyone append successful")
#     f.close()
# except:
#     print("file not found error occur")
# try:
#     f=open('C:/Users/HP/Documents/rakshit.txt','r')
#     print(f.read())
#     f.close()
# except:
#     print("file not found")
# import os
# os.remove("tania.py")
# import sys
# file_name=sys.argv[1]
# f=open(file_name,'w')
# f.write("hello")
# f.close()
# jjjjjfrjjrjjrjjjfcrklklfnknfnnfrnjoj
def fac(n):
    if n>0:
        f=n*fac(n-1)
        return f
    elif n==0:
        return 1
    else:
        raise ValueError
# num=int(input())
# try:

#     if num<0:
#         raise ValueError
#     else:
#         f=fac(num)
#         print(f)
# except ValueError:
#     print("negative number factorial dont exist")
    
num=int(input())
try:
    f=fac(num)
    print(f)
finally:
    print("code last")