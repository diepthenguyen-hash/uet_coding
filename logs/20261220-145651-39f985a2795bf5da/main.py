a= list(map(int, input().split()))
res = cur = a[:1]
for x in a[1:]:
    cur = cur + [x] if x> cur[-1] else [x]
    if len(cur)> len(res):
        res= cur
print(*res)