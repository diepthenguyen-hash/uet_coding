t=tuple(map(int, input().split()))
k=int(input())
if len(t)>0:
   k=k%len(t)
   t=t[k:]+t[:k]
print(t)