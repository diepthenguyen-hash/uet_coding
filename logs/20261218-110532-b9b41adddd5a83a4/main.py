a=eval(input())
#a=list(map(int, input().strip("[]").split(",")))
chan=[]
le=[]
for i in a:
    if i%2==0:
       chan.append(i)
    else:
       le.append(i)
chan.sort()
le.sort(reverse=True)
print(chan+le)