N=list(map(int, input().split()))
k=int(input())
T=0
for i in N:
    if len(i)==k:
       T+=i
print(T)

