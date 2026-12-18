n=int(input())
g=[]
for i in range(n):
    name=input().strip()
    g.append(name)
nemo=g.index("Nemo")
name1=g[nemo-1]
name2=g[(nemo+1)%n]
print(f"{name1} and {name2}")
    