def hamming_distance(x: int, y: int) -> int:
   T=0 
   while x>0 or y>0:
       if x%2!= y%2:
          T +=1
       x //= 2
       y //= 2
   return T

x, y = map(int, input().split())
print(hamming_distance(x, y))