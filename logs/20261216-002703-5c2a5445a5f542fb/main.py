a=list(map(int, input().split()))
n=len(a)
T=0
for i in range(1,n-1):
    if a[i]>a[i-1] and a[i]>a[i+1]:
       T+=a[i]
print(T)