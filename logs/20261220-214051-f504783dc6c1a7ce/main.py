N, M=map(int, input().split())
a= list(map(int, input().split()))
res=[]
for i in range(N-m+1):
    res.append(min(a[i :i+M]))
print(*res)