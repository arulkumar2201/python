n=232
n1=n
def reverse(n):
    c=0
    while n>0:
        c=c*10+n%10
        n//=10
    print(c)
a=reverse(n)

if n1==a:
    print("this is a palintrom")
else:
    print("this is a not palintrom")
def sum(a):
    for a in range(21):
        if a==15:
            continue
        elif a==17:
            continue
        print(a)
def add(a,b):
    print(a+b)
def sub(a,b):
    print(a-b)
def multi(a,b):
    print(a*b)
def floor(a,b):
    print(a//b)
def divi(a,b):
    print(a/b)
def madu(a,b):
    print(a%b)

if __name__=="guy":
    print("1")

def oddeven(a):
    while a<=70:
        if a%2==0:
            print(a,"even number")
        else:
            print(a,"odd number")
        a+=1











    
