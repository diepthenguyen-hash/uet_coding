arr=list(map(int, input().split()))
X=int(input())
def cap(arr, x):
  T=0
  n=len(arr)
  for i in range(n-1):
      for j in range(i+1,n):
          if arr[i]+arr[j]==X:
             T+=1
  return T
print(cap(arr, X))