'''try:
    z=0
    print(z)
except:
    print("name 'z' is not defined")

try:
    num=int(input("Enter the number:"))
    result=10/num
except ZeroDivisionError:
    print("num is not divisable by zero!!!")
except ValueError:
    print("invalid input!!")
else:
    print(result)
    

try:
    a=10+b
    print(a)

except NameError:
    print("variable not defined!!!")
finally:
    print("program executed...")

a="gowtham"
assert a=="gowtham"

print(a)

num=int(input("enter the number:"))
print(num)

if num>0:
    print(num)

try:
    a=0
    print(a)
except:
    print(" variable not defined")

finally:
    print("program successfully executed!!!")
try:
    a=int(input("enter the name:"))
    b=10/a
    print(b)
except ValueError:
    print("it is not value")
except ZeroDivisionError:
    print("it is zero")
assert a==0
print("jhbju")'''

a=input("enter the password:")
assert a=="mikasa"
try:
    print(a)
except ValueError:
    print("it is not value")
else:
    print("arul")
finally:
    print("the programe executed")












        
    


