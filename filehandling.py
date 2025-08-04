#open("file.txt","x")
'''
file=open("file.txt","w")
file.write("i am gowtham")
file.close()

file=open("file.txt","a")
file.write("\ti am arul")
file.close()

file=open("file.txt","r")
a=file.read()
print(a)

file=open("file.txt","a")
name=input("enter your name:")
place=input("enter your place:")
file.write("\n"+name+"\t"+place)
file.close()

file=open("file.txt","r")
a=file.read()
print(a)
file=open("task","w")
file.write("tanjiro")
file.close()
file=open("task","a")
file.write("\nkamado")
file=open("task","r")
a=file.read()
print(a)
file=open("task","r")
a=file.read()
print(a)


file=open("task","a")
name=input("enter the name:")
age=int(input("enter thr age:"))
file.write("\n"+name+"\t"+str(age))
file.close()
file=open("task","r")
a=file.read()
print(a)


name=input("Enter user name:")
password=input("Enter your password:")
file=open("task","r")
a=file.read().split("\n")
print(a)
for i in a:
    i=i.split("\t")
    if i[0]==name and i[1]==password:
        print("your login is successful")
        break
else:
    print("your login is not successful")'''
a="detail:"

for i in range(20):
    file=open("task","a")
    file.write(a+"\t"+"\t")
    file.close()
file=open("task","a")
file.write("\n""arul")
file.write("\t"+"\t"+"\t"+"thameem")
file.write("\t"+"\t"+"\t"+"gowtham")
file.write("\t"+"\t"+"\t"+"afsal")
file.write("\t"+"\t"+"\t"+"jana")
file.write("\n""18")
file.write("\t"+"\t"+"\t"+"\t"+"18")
file.write("\t"+"\t"+"\t"+"\t"+"18")
file.write("\t"+"\t"+"\t"+"\t"+"18")
file.write("\t"+"\t"+"\t"+"\t"+"18")
file.write("\n""akkur")
file.write("\t"+"\t"+"\t"+"akkur")
file.write("\t"+"\t"+"\t"+"akkur")
file.write("\t"+"\t"+"\t"+"akkur")
file.write("\t"+"\t"+"\t"+"akkur")
file.close()
