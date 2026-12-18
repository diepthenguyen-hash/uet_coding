n=int(input())
a=[]
while len(a)<n:
    dong= input().split()
    for i in dong:
        a.append(int(i))
pos=[]

for j in range(n-1,-1,-1): 
    if a[j]==7:
       pos.append(str(j))
if len(pos)>0:
   print(" ".join(pos))
else:
   print("Not found")
 