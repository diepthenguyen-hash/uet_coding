a=eval(input())
found=False
n=len(a)
for i in range(n):
    T=1
    for j in range(i+1,n):
        if a[i]==a[j]:
           T+=1
    if T>len(a)/2:
       print(a[i])
       found=True
       break
if not found:
    print("not found")