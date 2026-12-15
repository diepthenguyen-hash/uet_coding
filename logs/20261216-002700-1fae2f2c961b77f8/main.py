a=list(map(int, input().split()))
n=len(a)
tang=0
giam=0
for i in range(n-1):
    if a[i]<a[i+1]:
       tang+=1
    elif a[i]>a[i+1]:
       giam+=1
if tang==n-1:
   print("Tang")
elif giam==n-1:
   print("Giam")
else:
    print("Vo danh")
       