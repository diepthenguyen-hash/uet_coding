import ast 
intervals=ast.literal_eval(input())
queries=ast.literal_eval(input())
intervals.sort(key=lambda x:x[1]-x[0]+1)
res=[]
for q in queries:
    ans=-1
    for l, r in intervals:
        if l<=q<=r:
           ans=r-l+1
           break
    res.append(ans)
print(res)