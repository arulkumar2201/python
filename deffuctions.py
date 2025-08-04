

#default argument
'''def add(a,b):
    print(a+b)
add(5,56)


#key argument
def addition(*a):
    b=0
    for i in a:
        b+=i
    return b
print(addition(50,40,60))

#arbitary argument
def details(**data):
    print(data["place"])

details(name="arul",age=17,place="myd")'''


'''def school(**data):
    return (data["name"])
print(school(place="akkur",name="kalai"))

def emp(**data):
    return(data[input("enter the data:")])
print(emp(place="akkur",name="tanjiro",age="18"))

def std(a):
    if a>550:
        print("he get A Grade")
    elif a>450:
        print("he get B Grade")
    elif a>350:
        print("he get C Grade")
    else:
        print("he failed :[")
std(int(input("enter the mark:")))'''

'''def gmail(a):
    j=0
    for i in a:
        if i=="@":
           j+=2
           
    if j>0:
        print("this is gmail")
    else:
        print("this is not gmail")
gmail(input("enter the gmail:"))
π=3.14


π=3.14
r=4
h=4
b=2
w=5
l=8
def shape(s):
    
    if s=="circle":
        print(π*r**2)
    elif s=="triangle":
        print(1/2*h*b)
    elif s=="rectangle":
        print(l*w)
    else:
        print("syntax error")
shape("circle")


def circle(r):
    return(pi*r**2)
def triangle(h,b):
    return(1/2*h*b)
def rectangle(l,w):
    return(l*w)
l=8
pi=3.14
h=50
b=50
w=45


j=int(input("enter the number"))
if(1==j):
    print(circle(int(input("enter the r value:"))))
elif 2==j:
    print(triangle(int(input("enter the l value:")),(int(input("enter the w value:")))))
elif 3==j:
    print(rectangle(l,w))
else:
    print("syntax error")

def mark():
    m1=int(input("enter the tamil mark:"))
    m2=int(input("enter the english mark:"))
    m3=int(input("enter the social mark:"))
    m4=int(input("enter the maths mark:"))
    m5=int(input("enter the chemistry mark:"))
    return(m1,m2,m3,m4,m5)

def total():
    m1,m2,m3,m4,m5=mark()
    total=m1+m2+m3+m4+m5
    print(total)
    return(total)
    


def average():
    average=total()//5
    print(average)
    return(average)


def grade():
    t=total()
    a=average()
    if t>=450 and a>=90:
        print("he get A Grade")
    elif t>400 and a>80:
        print("he get B Grade")
    elif t>350 and a>70:
        print("he get c Grade")
    else:
        print("he failed")
    return total
    return a
grade()'''
#oddeven in def 
'''a=1
def oddeven(a):
    for a in range(20):
        if a%2:
            print(a,"a is odd")
        else:
            print(a,"a is even")
oddeven(a)'''

'''def nnn(a,b):
    print(a+b)
nnn(2,2)'''




#key word
'''def nnn(*a):
    r=0
    for x in a:
        r+=x
    return r    
print(nnn(76,87,98))'''

#recursion

'''def fact(n):
    if n==0:
        return 1
    else:
        return n*fact(n-1)
print(fact(5))'''
    

#lambda

'''add=lambda x,y:x+y
print(add(2,3))

add=lambda x,y:x-y
print(add(2,3))

add=lambda x,y:x*y
print(add(2,3))

add=lambda x,y:x/y
print(add(2,3))


a=(1,2,3,4,5,6,7,8,9)
python=map(lambda i:i*2,a)
print(tuple(python))'''

#filtering

'''python2=filter(lambda j:j%2==0,a)
print(tuple(python2))

python3=filter(lambda h:h%2,a)
print("odd no",tuple(python3))

a=[1,2,3,4,5,6,7,8,9]
arul=filter(lambda j:j==8,a)
print(list(arul))

a=(1,2,7)
python=map(lambda i:i*2,a)
print(tuple(python))

arul=filter(lambda j:j%2,a)
print(tuple(arul))'''
a=1
def sum(a):
    for a in range(21):
        if a==15:
            continue
        elif a==17:
            continue
        return(a)
print(sum(1))






