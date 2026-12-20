
s= list(input().strip())
n=len(s)
res="".join(s)
for i in range(n):
    for j in range(i+1,n):
        if i == 0 and s[j]=='0':
            continue 
        s[i], s[j]=s[j], s[i]
        cur = ''.join(s)
        if cur < res:
            res=cur
        s[i], s[j]=s[j], s[i]
print(res)