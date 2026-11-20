'''
a = "8"
print(type(a))
'''
a = int(input("a ="))
b = int(input("b ="))


if a == b:
    print("Draw")

if a == "r" and b =="p":
    print("b has won")

if a == "r" and b =="s":
    print("a has won")

if a == "s" and b =="p":
    print("a has won")

else:
    print("error")

'''
from turtle import *


forward(100)
left(90)
forward(100)
left(90)
forward(100)
left(90)
forward(100)
left(90)
forward(100)
left(90)
forward(100)
left(90)


right(45)
forward(71)
left(90)
forward(75)


a = input()
'''
'''
l = [9,10,5,7,2,1,4,3,6,8 ]
a = 0
for j in range(len(l)):
    for i in range (len(l)-1-j):
        a += 1
    if l[i]>l[i+1]:
        l[i],l[i+1] = l[i+1],l[i]
        
print(l, a)
'''
'''
a = 5
b = 10
def f():
    a = 7
    print(a+b)
f()
print(a+b)
b = 15
print(a+b)
'''








