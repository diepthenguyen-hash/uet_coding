nums=list(map(int, input().strip("[]").split(",")))
def do_dai(nums):
  
  n=len(nums) 
  d=[1]*n

  for i in range(n):
      for j in range(i+1,n):
          if nums[i]<nums[j]:
             if d[i]+1>d[j]:
                d[j]=d[i]+1
  return max(d)
print(do_dai(nums))