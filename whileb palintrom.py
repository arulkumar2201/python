a=343
b=a
r=0
while(a>0):
     r=(r*10)+a%10
     a//=10
print(r)
if b==r:
   print("it is palintrom")
else:
   print("it is not palintrom")
