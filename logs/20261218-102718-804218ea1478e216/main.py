a=list(map(int, input().split()))
n=int(input())
if [str(i) for i in range(n-1,-1,-1) if a[i]==7]:
   print(" ".join(pos))
else:
   print("Not found")
 