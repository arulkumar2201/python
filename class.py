'''class student:
    def __init__(self, name, age, grade):
        self.name=name
        self.age=age
        self.grade=grade
    def display(self):
        print(f"name:{self.name}\nage:{self.age}\ngrade:{self.grade}")
a=input("enter the name:")
b=int(input("enter the age:"))
c=input("enter the grade:")
stu=student(a,b,c)
stu.display()

class employe:
    def __init__(self,name,id,salary):
        self.name=name
        self.id=id
        self.salary=salary
    def display(self):
        print(f"name:{self.name}\nid:{self.id}\nsalary:{self.salary}")
emp=employe("arul",54674698,300000)
print(emp.id,emp.name,emp.salary)
emp.display()


class demonslayer:
    def __init__(self,name,age,power):
        self.name=name
        self.age=age
        self.power=power
    def display(self):
        print(f"name:{self.name}\nage:{self.age}\npower:{self.power}")
a=demonslayer("tanjro",17,"water breathing and sun breathing")
print(a.name,a.age,a.power)
a.display()'''
    
'''class bank:
    def __init__(self,account_number,account_name,balance): 
        self.account_number=account_number
        self.account_name=account_name
        self.balance=balance
    def display(self):
        print(f"account_number:{self.account_number}\naccount_name:{self.account_name}\nbalance:{self.balance}")
b=int(input("enter the account number:"))
c=input("enter the account name:")
d=int(input("enter the balance:"))
a=bank(b,c,d)
print(a.account_number,a.account_name,a.balance)
a.display()'''

#inheritance

'''class student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade
    def display(self):
        print(f"Name: {self.name}\nAge: {self.age}\nGrade:{self.grade}")
class school(student):
    def __init__(self, name, age, grade, schoolname,total):
        super().__init__(name, age, grade)
        self.schoolname = schoolname
        self.total = total
    def display(self):
        super().display()
        print(f"SchoolName:{self.schoolname}\nTotal:{self.total}")
class mainbranch(school):
    def __init__(self, name, age, grade, schoolname, total,place,year):
        super().__init__(name, age, grade, schoolname, total)
        self.place = place
        self.year=year
    def display(self):
        super().display()
        print(f"Place:{self.place}\nyear:{self.year}")
b=input("enter the name:")
c=int(input("enter the age:"))
d=input("enter the grade:")
e=input("enter the school name:")
f=int(input("enter the total:"))
g=input("enter the place:")
h=int(input("enter the year:"))
a=mainbranch(b,c,d,e,f,g,h)
print(a.name,a.age,a.grade,a.schoolname,a.total,a.place,a.year)
a.display()'''

'''file=open("task","w")
class hospital():
    def __init__(self, hospital_name,person_name,age):
        self.hospital_name=hospital_name
        self.person_name=person_name
        self.age=age
    def display(self):
        print(f"hospital_Name: {self.hospital_name}\nPersonName: {self.person_name}\nage:{self.age})")
b=input("enter the hospital name:")
c=input("enter the person name:")
d=input("enter the place:")
a=hospital(b,c,d)
h=a.display()
file.write(str(h))
file.close()'''

#abstract
'''from abc import ABC, abstractmethod

class person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.age=age
    @abstractmethod
    def display(self):
        print(f"Name: {self.name}\nage: {self.age}")
class student(person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade
    def dispaly(self):
        super().display()
        print(f"Grade: {self.grade}")
a=student("Arul",20,"A")
a.display()

class family():
    def __init__(self, husband_name, age):
        self.husband_name = husband_name
        self.age = age
    def display(self):
        print(f"HusbandName: {self.husband_name}\nage: {self.age}")
class couple(family):
    def __init__(self,husband_name,age,wife_name,age1):
        super().__init__(husband_name,age)
        self.wife_name = wife_name
        self.age1 = age1
    def display(self):
        super().display()
        print(f"WifeName: {self.wife_name}\nage: {self.age}")
a=input("enter the husband name:") 
b=int(input("enter the age:")) 
c=input("enter the wife name:")
d=int(input("enter the age:"))
r=couple(a,b,c,d)
r.display()
file=open("task","a")
class hospital:
    def __init__(self,hospital_name, place):
        self.hospital_name = hospital_name
        self.place = place
    def display(self):
        print(f"HOSPITAL_Name: {self.hospital_name}\nPlace: {self.place}")
class doctor(hospital):
    def __init__(self,hospital_name, place,doctor_name,experience):
        super().__init__(hospital_name, place)
        self.doctor_name = doctor_name
        self.experience = experience
    def display(self):
        super().display()
        print(f"DoctorName: {self.doctor_name}\nExperience: {self.experience}")
class patient(doctor):
    def __init__(self,hospital_name, place,doctor_name,experience,patient_name,patient_age):
        super().__init__(hospital_name, place,doctor_name,experience)
        self.patient_name = patient_name
        self.patient_age = patient_age
    def display(self):
        super().display()
        print(f"PatientName: {self.patient_name}\nPatientAge: {self.patient_age}")
a=input("enter the hospital:")
b=input("enter the place:")
c=input("enter the doctor name:")
d=input("enter the experience:")
e=input("enter the patient name:")
f=int(input("enter the patient age:"))
r=patient(a,b,c,d,e,f)
file.write(r.hospital_name+"\n"+r.place+"\n"+r.doctor_name+"\n"+r.experience+"\n"+r.patient_name+"\n"+str(r.patient_age))
file.close()
r.display()'''
#POLY
'''class office:
    def name(self):
        return("some name")
    def job(self):
        return("some job")
    def colour(self):
        return("some colour")
    def height(self):
        return("some height")
class emp_1(office):
    def name(self):
        return("gowtham")
    def job(self):
        return("driver")
    def colour(self):
        return("sandle")
    def height(self):
        return("tall")
class emp_2(office):
    def name(self):
        return("thameem")
    def job(self):
        return("teacher")
    def colour(self):
        return("white")
    def height(self):
        return("tall")
class emp_3(office):
    def name(self):
        return("tanjiro")
    def job(self):
        return("demon slayer")
    def colour(self):
        return("white")
    def height(self):
        return("tall")
class emp_4(office):
    def name(self):
        return("taki")
    def job(self):
        return("engineer")
    def colour(self):
        return("white")
    def height(self):
        return("tall")
a=[emp_1(),emp_2(),emp_3(),emp_4()]
for i in a:
    print(i.name()+"\n",i.job()+"\n",i.colour()+"\n",i.height())'''
#encapsulation
'''class student:
    def __init__(self, name, age, grade):
        self.__name = name
        self.__age = age
        self.grade = grade
    def getterage(self):
        return self.__age
    def gettername(self):
        return self.__name
    def settername(self,name):
        self.__name = name
    def setterage(self,age):
        self.__age = age
    
a=student("arul",17,"A")
print(str(aprint.getterage())+"\n"+a.gettername())
a.settername("gowtham")
a.setterage(20)
print(a.gettername())

class bank:
    def __init__(self, name,password):
        self.name = name
        self.__password = password
    def getterpassword(self):
        return self.__password
    def setterpassword(self,password):
        self.__password = password
a=bank("arul",50786,78575)
print(a.getterpassword())
a.setterpassword("mikasa")
print(a.getterpassword())

class instagram:
    def __init__(self,username,password):
        self.username = username
        self.__password = password
    def getterpassword(self):
        return self.__password
b=input("enter the password:")
a=instagram("tanjiro_kamado_2t2",b)
print(a.getterpassword())
if a.getterpassword()=="mikasa":
    print("login sucess")
else:
    print("login failed")
a="Introduction to python","why python?","python feature","python software installation"
b=iter(a)
(next(b))
print(next(b))
print(next(b))
print(next(b))
a="arul","17","akkur","my fav anime girl mikasa"
b=iter(a)
print(next(b))
print(next(b))
print(next(b))
print(next(b))'''
#poly task
'''class hospital:
    def name(self):
        return("some name")
    def disease(self):
        return("some disease")
    def type(self):
        return("some type")
class patient_1(hospital):
    def name(self):
        return("gowtham")
    def disease(self):
        return("cancer")
    def type(self):
        return("adult")
class patient_2(hospital):
    def name(self):
        return("thameem")
    def disease(self):
        return("heart attack")
    def type(self):
        return("kid")
class patient_3(hospital):
    def name(self):
        return("jana")
    def disease(self):
        return("stomach pain")
    def type(self):
        return("adult")
class patient_4(hospital):
    def name(self):
        return("afsal")
    def disease(self):
        return("eye pain")
    def type(self):
        return("adult")
class patient_5(hospital):
    def name(self):
        return("sebi")
    def disease(self):
        return("brain cancer")
    def type(self):
        return("child")
class patient_6(hospital):
    def name(self):
        return("aseel")
    def disease(self):
        return("kidney failure")
    def type(self):
        return("adult")
class patient_7(hospital):
    def name(self):
        return("absar")
    def disease(self):
        return("mental")
    def type(self):
        return("child")
a=[patient_1(),patient_2(),patient_3(),patient_4(),patient_5(),patient_6(),patient_7()]
for i in a:
    print(i.name(),"\n",i.disease(),"\n",i.type())'''

#generator

'''def a():
    for i in range(10):
        yield(i)
b=a()
for j in b:
    print(j)'''
#closure
'''def outer(a):
    def inner(b):
        c=a+b
        print(c)
    return inner
d=outer(5)
d(5)
#decorator
def abc(a,b):
    print(a+b)
b=abc
b(1,2)


#GUI

from tkinter import*
root=Tk()
root.mainloop()'''
import qrcode
a=qrcode.make("arul")
a.save("qrcode.png")
