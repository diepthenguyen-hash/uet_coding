arr=list(map(int, input().split()))
def dem(arr):
  so=arr[0]
  lan=0
  for i in arr:
      t=0
      for j in arr:
          if i==j:
             t+=1
      if t>lan:
         lan=t
         so=i
      return so, lan 
so, lan = dem(arr)
print(f"{so} xuat hien nhieu nhat, som nhat, {lan} lan")