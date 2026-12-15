a=input().split()
res={}
for i in a:
    k, v = i.split(':')
    if k not in res:
       res[k]=[]
    res[k].append(v)
print(res)