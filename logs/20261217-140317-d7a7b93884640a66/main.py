def factorial(n) -> int:
  T = 1
  for i in range(1, n+1):
      T *= i      
  return T
n = int(input())
print(factorial(n))