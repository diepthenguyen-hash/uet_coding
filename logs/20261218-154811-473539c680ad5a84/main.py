a=eval(input())
t=[]
n=len(a)

for i in range(n):
    T=0
    for j in range(i+1,n):
        if a[i]>a[j]:
           T+=1
    t.append(T)  
print(t)