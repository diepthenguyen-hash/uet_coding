#a=eval(input())
#b=eval(input())
#res=a.copy()
#for k, v in b.items():
#     if k in res:
#        res[k]+=v
#     else:
#        res[k]=v
#print(dict(sorted(res.items())))

a=eval(input())
b=eval(input())
res=a.copy()
for k, v in b.items():
    if k in res:
       res[k]+=v
    else:
       res[k]=v
print(res)