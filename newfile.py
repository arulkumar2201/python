#open("new.txt","x")

file=open("new.txt","a")
name=input("enter your name:")
password=input("Enter your password:")
file.write(name+"\t"+password+"\n")
file.close()
'''name=input("Enter user name:")
password=input("Enter your password:")
file=open("new.txt","r")
a=file.read().split("\n")
print(a)
for i in a:
    i=i.split("\t")
    if i[0]==name and i[1]==password:
        print("your login is successful")
        break
else:
    print("your login is not successful")'''





