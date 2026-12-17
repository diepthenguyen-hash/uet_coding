def binary_search(arr, left, right, target):
    left, right = 0, len(arr)-1
    while left <= right:
        x = (left+right)//2
        if arr[x]==target:
           return x
        elif arr[x]<target:
           left=x+1
        else:
           right=x-1
    return -1
          
    