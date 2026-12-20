a=list(map(int, input().split()))
a[0::2]=sorted(a[0::2])
print(*a)