arr=list(map(int, input().split()))
x=int(input())
def count_occurrences(arr, x):
  T=0

  for i in arr:
      if i==x:
         T+=1
  return T
  print(count_occurrences(arr, x))