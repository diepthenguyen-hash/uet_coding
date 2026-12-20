n=int(input())
side=input().strip()
if side =='L':
   k=(n+1)//2
   T=k+(k-1)//12
   print(2*T-1)
else:
   k=n//2
   T=k+(k-1)//12
   print(2*T)