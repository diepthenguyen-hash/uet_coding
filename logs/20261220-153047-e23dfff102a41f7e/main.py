import math
def is_p(x):
  if x<4:
      return False
  for i in range(2, int(math.isqrt(x))+1):
      if x%i==0:
         return True
  return False
n=int(input())
res, cur=[], []
for i in range(4, n):
    if is(i):
        cur.append(i)
        if len(cur) > len(res):
            res=cur[:]
    else:
        cur=[]
print(*res, sep=", ")
      