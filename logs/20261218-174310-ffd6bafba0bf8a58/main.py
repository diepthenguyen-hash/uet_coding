ds = []
for i in "ABCD":
    tu=input().strip().lower()
    ds.append([tu, i])
ds.sort()
for tu, i in ds:
    print(i, end=" ")