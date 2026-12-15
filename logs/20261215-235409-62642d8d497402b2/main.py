#a= list(map(int, input().split()))
#k=int(input())
#p=set()

#n=len(a)
#for i in range(n):
   # for j in range(i+1,n):
  #     if a[i]+a[j]==k:
 #         p.add((a[i], a[j]))
#print(sorted(list(p)))

a=list(map(int, input().split()))
k=int(input())
p=set()
n=len(a)
for i in range(n):
    for j in range(i+1,n):
        if a[i]+a[j]==k:
           p.add((a[i], a[j]))
print(sorted(list(p)))