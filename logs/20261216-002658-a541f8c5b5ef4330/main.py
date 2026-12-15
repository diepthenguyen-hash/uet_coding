a=input().split()
k=int(input())
res={}
for i in range(0, len(a), 2):
    key=a[i]
    val=int(a[i+1])
    if val>k:
       res[key]=val
print(res)