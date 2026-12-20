N, M=map(int, input().split())
a= list(map(int, input().split()))
res=[]
cur=sum(a[:M])
min=cur
min_x=0
for i in range(1, N-M+1):
    cur=cur-a[i-1]+a[i+M-1]
    if cur <min:
       min=cur
       min_x=i
print(*a[min_x : min_x+M])