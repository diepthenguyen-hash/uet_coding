a=list(map(int, input().split()))
le=[]
for i in a:
    if i%2!=0:
       le.append(i)
le.sort()
kq=[]
vtl=0
for x in a:
    if x%2==0:
       kq.append(x)
    else:
        kq.append(le(vtl))
        vtl+=1
print(*kq)