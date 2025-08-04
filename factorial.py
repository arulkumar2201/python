''''def factorial(n):
    if n==0:
        return 1
    else:
        return n*factorial(n-1)

print(factorial(0))'''
'''def tanjiro(s):
    if s==0:
        return 1
    else:
        return s*tanjiro(s-1)
print(tanjiro(6))'''



def fibonoci(n):
     f=0
     s=1
     for i in range(n):
          print(f)
          temp=f+s
          f=s
          s=temp
fibonoci(100)

          

         
     
