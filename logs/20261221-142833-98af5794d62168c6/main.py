def classifyNumber(n):
   S=0
   for i in range(2,n):
       if n%i==0:
          S+=i
   if S==n:
      return 0
   elif S<n:
      return -1
   else:
      return 1
      
n = int(input())
print(classifyNumber(n))