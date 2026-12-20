N, T=map(int, input().split())

ntt=[31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
if T<1 or T>12 or N<1 or N>ntt[T-1]:
   print("invalid")
else:
   ttn=sum(ntt[:T-1])+N
   print(ttn)