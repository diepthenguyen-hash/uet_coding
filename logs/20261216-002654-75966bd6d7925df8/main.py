a = list(map(int, input().split()))
try:
    b = list(map(int, input().split()))
except:
    b=[]
res=[]
for i in a:
    if i in b and i not in res:
       res.append(i)
print(res)  