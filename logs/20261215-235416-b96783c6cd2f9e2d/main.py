#a= input().split()
#new={}
#for i in range(0, len(a), 2):
#    key = a[i]
#    val = a[i+1]
#    new[val]=key
#print(new)

a=input().split()
new={}
for i in range(0, len(a), 2):
    key=a[i]
    val=a[i+1]
    new[val]=key
print(new)
