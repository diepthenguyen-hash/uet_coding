a=map(int, input().split())
res=[]
T=0
for i in a:
    T+=i
    res.append(T)
print(res)