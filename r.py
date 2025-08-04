#while using else

i=1
while(i<10):
    print(i)
    i+=2
else:
    print("end of the loop")


#while using break

i=1
while(i<20):
    print(i)
    if(i==13):
        break
    i+=2


#while using palintrom

a=123
b=a
r=0
while(a>0):
    r=(r*10)+(a%10)
    a//=10
print(r)
if(b==r):
    print("this is not palintrom")
else:
    print("this is palintrom")

