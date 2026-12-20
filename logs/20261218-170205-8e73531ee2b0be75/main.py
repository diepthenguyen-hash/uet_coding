def max_subarray_mod(nums, m):
  T=0tong%
  n=len(nums)
  for i in range(n):
      t=0
      for j in range(i,n):
          t+=num[j]
          T=max(T, t%m)
  return T
print(max_subarray_mod(nums, m))