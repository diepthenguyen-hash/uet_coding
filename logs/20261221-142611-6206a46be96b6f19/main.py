def classifyNumber(n):
   S=0
   for i in range(2,n):
       if n%i==0:
          S+=i
   return S
      
n = int(input())
print(classifyNumber(n))