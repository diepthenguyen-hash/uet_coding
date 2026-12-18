nums=list(map(int, input().strip("[]").split(",")))
def do_dai(nums):
  t=0
  for i in nums:
      for j in nums:
          if i<j:
             t+=1
  return t
print(do_dai(nums))