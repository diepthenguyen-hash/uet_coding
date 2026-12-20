a=list(map(int, input().split()))
dp = [[x] for x in a]
for i in range(len(a)):
    for j in range(i):
        if a[j]<= a[i] and len(dp[j])+1>len(dp[i]):
            dp[i]=dp[j]+[a[i]]
print(*max(dp, key=len))