ds = []
for i in "ABCD":
    tu=input().strip()
    ds.append([tu, i])
ds.sort()
for tu, i in ds:
    print(i, end=" ")