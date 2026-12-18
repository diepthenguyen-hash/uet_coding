arr=list(map(int, input().split()))
x=int(input())
n=len(arr)
T=0
def count_occurrences(arr, x):
  

for i in n:
    if arr[i-1]==x:
       T+=1
return T
print(count_occurrences(arr, x))