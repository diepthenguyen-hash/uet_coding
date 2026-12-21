def classifyNumber(n):
    # add your code here
  S=0
  for i in range(2,n/2):
      if n%i==0:
         S+=i
  return S
      
n = int(input())
print(classifyNumber(n))