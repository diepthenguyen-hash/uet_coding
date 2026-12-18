def binary_search(arr, left, right, target):

    while left <= right:
        x = (left+right)//2
        if arr[x]==target:
           return x+1
        elif arr[x]<target:
           left=x+1
        else:
           right=x-1
    return -1
arr=list(map(int, input().split()))         
target=int(input())
print(binary_search(arr, 0, len(arr-1), target))