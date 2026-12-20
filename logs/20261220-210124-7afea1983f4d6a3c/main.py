a=input().split()
k=int(input())
sx=[]
vtsx=0
kq=[]
for i in a:
    if len(i)==k:
       sx.append(int(i))
sx.sort()
for x in a:
    if len(x)==k:
       kq.append(str(sx[vtsx]))
       vtsx+=1
    else:
       kq.append(x)
print(" ".join(kq))