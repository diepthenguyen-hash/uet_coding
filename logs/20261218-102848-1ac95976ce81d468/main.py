n=int(input())
a=list(map(int, input().split()))

pos= [str(i) for i in range(n-1,-1,-1) if a[i]==7]
if pos:
   print(" ".join(pos))
else:
   print("Not found")
 