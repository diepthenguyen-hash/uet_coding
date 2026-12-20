def max_subarray_mod(nums, m):
  T=0
  n=len(nums)
  for i in range(n):
      t=0
      for j in range(i,n):
          t+=nums[j]
          T=max(T, t%m)
  return T
nums=eval(input())
m=int(input())
print(max_subarray_mod(nums, m))