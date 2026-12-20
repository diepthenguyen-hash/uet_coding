N, M=map(int, input().split())
a= list(map(int, input().split()))
res=[]
for i in range(N-M+1):
    res.append(a[i:i+M])
print(*res)