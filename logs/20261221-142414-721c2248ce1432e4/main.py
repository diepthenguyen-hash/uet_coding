def classifyNumber(n):
    # add your code here
  S=0
    for i in range(2,n):
        if n%i==0:
           S+=i
  return T
      
n = int(input())
print(classifyNumber(n))