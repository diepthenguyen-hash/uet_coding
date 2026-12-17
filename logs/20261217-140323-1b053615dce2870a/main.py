def sum_of_digits(n: int) -> int:
  T= 0
  while n>0:
    
          T += n%10
          n//=10
  return T
n = int(input())
print(sum_of_digits(n))