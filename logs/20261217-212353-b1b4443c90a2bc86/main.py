arr=list(map(int, input().split()))
def do_dai(arr):
  t=0
  for i in arr:
      for j in arr:
          if arr[i]<arr[j]:
             t+=1
  return t
print(t)