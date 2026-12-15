a=tuple(map(int, input().split()))
res1=()
res2=()
for i in a:
    if i%2==0:
       res1+=(i,)
    else:
       res2+=(i,)
print(res1)
print(res2)