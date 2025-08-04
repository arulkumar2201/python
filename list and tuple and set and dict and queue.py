'''fruits=["apple","orange","banana",]
print(fruits)

fruits.append("dragon fruits")
print(fruits)

fruits.append("green apple")
print(fruits)

fruits.remove("dragon fruits")
print(fruits)
                                 
fruits.insert(3,"red apple")
print(fruits)

fruits.pop()
print(fruits)

fruits.pop(2)
print(fruits)

a=fruits.copy()
print(a)

b=fruits.count("apple")
print(b)
fruits.reverse()
print(fruits)

print(len(fruits))




print(fruits[0:-1])

fruits.clear()
print(fruits)

a=[1,2,3,4,5,6]
print(max(a))
print(sum(a))
b=[1,4,5,7]
a.extend(b)
print(a)

a=["arul"]
a.append(input("enter the name a:"))
a.append(input("enter the name b:"))
a.append(input("enter the name c:"))
a.append(input("enter the name d:"))
a.append(input("enter the name e:"))
a.append(input("enter the name f:"))
a.append(input("enter the name g:"))
print(a)

person1=[]
for i in range(4):
    n=input("enter the name:")
    m=int(input("enter the age:"))
    person2=[n,m]
    person1.append(person2)
    if(m<18):
        person2.remove(n)
    
print(person1)

a=[]
for i in range(2):
    h=input("enter the name:")
    k=int(input("enter the age:"))
    r=int(input("enter the mobile no:"))
    b=[h,k,r]
    a.append(b)
    if (k<20):
        b.remove(r)
        b.remove(h)
print(a)'''


'''
a=["gowtham",45]
print(type(a))  

b=("arul",54)
print(type(b))

print(list(b))
print(tuple(a))

print(b[0])'''

#set

'''s={"arul"," gowtham","afsal","afsal"}
print(type(s))
print(s)


print("arul" in s)
print("kowtham" not in s)


a=set('arul')
b=set('aruljothi')
print(a)
print(b)

print("a-b",a-b)
print("b-a",b-a)'''


#dictionary

'''dic={"name":"arul",
"age":17,"name":"gowtham","age":17}
print(dic)
print(type(dic))'''


#queue

'''from collections import deque
q=deque(["arul","gowtham","thameem"])
print(q)

q.popleft()
print(q)'''
#
'''a=set("hjuhuihuh fff")
b=set("oihijo fff")
print(a-b)



dic={"name":"arul","a
ge":17,"name":"gowtham","age":17}
print(dic)


print(dic.keys())
print(dic.values())
print(dic.items())

print(dic["name"])
dic["place"]="akkur"
print(dic)
keys="arul","fguig"
values="hgiug"
print(dic.fromkeys(keys,values))

a={"arul":"iubgiu"}
dic.update(a)
print(dic)
print(len(dic))




dic.setdefault("vijay","ibghju")
print(dic)


dic={}
keys=("arul","gowtham","thameem","afsal")
values=("jkghjh")
print(dic.fromkeys(keys,vlaues))

dic={}
keys=("raju","jaggu","bheem ","kalliya")
values=("chukki")
print(dic.fromkeys(keys,values))

dic={"name":"arul","age":17,"place":"akkur"}
dic["a"]="vijay"
dic.setdefault("vijay",17)
print(dic)'''

list=[]
n=int(input("Enter the number of details:"))
for i in range(n):
    print("Enter the ",i, " details:")
    name=input("Enter the name:")
    age=int(input("Enter the age:"))
    place=input("Enter the place:")
    dic={"name":name,"age":age,"place":place}
    list.append(dic)
print(list)














    
