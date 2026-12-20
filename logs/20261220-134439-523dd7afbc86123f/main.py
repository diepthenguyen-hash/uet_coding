a=list(map(int, input().split()))

n=len(a)
for i in range(n):
    T=0
    for j in range(i+1,n):
        if a[i]==a[j]:
           T+=1
           if T>len(a)/2:
              print(a[i])
           else:
              print("not found")
    