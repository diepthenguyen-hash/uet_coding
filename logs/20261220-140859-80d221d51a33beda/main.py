N=input().split()
k=int(input())
T=0
for i in N:

    if len(i)==k:
         s=int(i)
       T+=s
print(T)

