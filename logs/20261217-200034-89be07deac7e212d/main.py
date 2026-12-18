arr=list(map(int, input().split()))
x=int(input())

T=0
def count_occurrences(arr, x):
  

  for i in arr:
      if i==x:
         T+=1
  return T
  print(count_occurrences(arr, x))