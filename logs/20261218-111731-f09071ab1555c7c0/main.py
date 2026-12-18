s=input().strip()
k=int(input())
bo = len(s) - k
kq=[]
for i in s:
    while bo > 0 and kq and kq[-1] < i:
        kq.pop()
        bo-=1
    kq.append(i)
print("".join(kq[:k]))