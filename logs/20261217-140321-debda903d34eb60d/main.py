def is_perfect_number(x:int) -> bool:
  if x<=1:
     return False
  T=1
  for i in range(2, x):
     if x % i==0:
        T += i
  if T == x:
      return True
  else:
      return False

x = int(input())
print(is_perfect_number(x))