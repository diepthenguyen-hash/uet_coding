N, M=map(int, input().split())
a= list(map(int, input().split()))
res=[]
cur=sum(a[:M])
min=cur
minx=0
for i in range(1, N-M+1):
    cur=cur-a[i-1]+a[i+M-1]
    if cur <min:
       min=cur
       minx=i
print(*a[minx : minx+M])