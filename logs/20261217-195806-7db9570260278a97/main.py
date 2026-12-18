arr=list(map(int, input().split()))
x=int(input())
n=len(arr)
def count_occurrences(arr, x):
  
T=0
for i in n:
    if arr[i]==x:
       T+=1
return T
print(count_occurrences(arr, x))