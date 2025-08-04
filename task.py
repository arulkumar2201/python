'''def reverse(n):
    c=0
    while n>0:
        c=c*10+n%10
        n//=10
    return(c)
    print(reverse(34))
def sqr(n):
    return n*n
b=11
a=reverse(b)
c=sqr(a)
d=sqr(b)
e=reverse(d)
if (c==e):
    print("it is addum")
else:
    print("if is not addum")


def odd(a):
    while(a<30):
        if a%2:
            print(a,"odd number")
        a+=1
    return(a)
print(odd(1))
def even(b): 
    while(b<30):
        if b%2==0:
             print(b,"even number")
        b+=1
    return(b)
print(even(1))
def oddeven(a):
    while a<10:
         if a%2==0:
             print(a,"even number")
         elif a%2:
             print(a,"odd number")
         a+=1
oddeven(1)
a=int(input("enter the number a:"))
b=int(input("enter the number b:"))
c=int(input("enter the number c:"))
def add(a,b):
    return(a+b)
def multi(a,b):
    return(a*b)
def sub(a,b):
    return(a-b)
def divi(a,b):
    return(a/b)
def folo(a,b):
    return(a//b)
def madu(a,b):
    return(a%b)
while a<10:
    while b<10:
     if c==1:
        print(add(a,b))
     elif c==2:
        print(multi(a,b))
     elif c==3:
        print(sub(a,b))
     elif c==4:
        print(divi(a,b))
     elif c==5:
        print(folo(a,b))
     elif c==6:
        print(madu(a,b))
     a+=1

c=int(input("enter the number:"))
n=12
w=n
def reverse(n):
    c=0
    while n>0:
        c=c*10+n%10
        n//=10
    return c


def sqr(n):
    return n*n

def factorial(n):
    if n==0:
        return 1
    else:
        return n*factorial(n-1)
r=reverse(n)
s=sqr(r)
a=sqr(n)
d=reverse(a)

if c==1:
    print(reverse(123))
elif c==2:
    print(factorial(5))
elif c==3 or s==d:
    print("it is addum")


a=[]
for i in range(4):
    m=input("enter the name:")
    n=int(input("enter the age:"))
    o=int(input("enter the mobile.no:"))
    b=[m,n,o]
    a.append(b)
    if n>18:
        b.remove(m)
        b.remove(o)
print(a)'''

a=[]
for i in range(2):
    b=input("enter the name:")
    c=int(input("enter the age:"))
    d=int(input("enter the place:"))
    g=[b,c,d]
    a.append(g)
    if c>20:
        a.remove(b)
        a.remove(d)
print(a)
        



