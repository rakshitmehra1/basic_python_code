# round function use for round of in python 
# syntax round(number,no of decimal digit)   default is 0 no. of digit
print(round(7)) #it will give int 7 as output
print(round(7,2)) #it will also givve int 7 not float
print(round(7.65466654,2)) #round off till 2 dicimal place
# if decimal<5 less number and if >5 next number
# tie breaker ie  decimal=5 in this case python return nearest even num
print(round(7.5)) #output=8
print(round(6.5)) #output=6
# in round off only int are input
# negative dif=git round off if doubt visit lec 21
# in this 10^-no of digit
# and find closest multiple of them using roundoff
print(round(674,-2))
print(round(1212,-1))
print(round(12.344,-1))
print(round(-2.5))
 