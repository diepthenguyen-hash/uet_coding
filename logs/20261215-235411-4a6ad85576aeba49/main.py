#a=list(map(int, input().split()))
#max_T=0
#res=a[0]
#for i in a:
 #   T=0
  #  for j in a:
   #     if i == j:
    #       T+=1
    #if T > max_T or T==max_T  and i<res:
     #  max_T=T
      # res = i
#print(res)

a=list(map(int, input().split()))
#max_T=0
#res=a[0]
#for i in a:
#    T=0
#    for j in a:
#        if i==j:
#           T+=1
#    if T >max_T or T==max_T and i<res:
#        max_T=T
#        res=i 
#print(res)

max_T=0
res=a[0]
for i in a:
    T=0
    for j in a:
        if i==j:
           T+=1
    if T>max_T or T==max_T and i<res:
       max_T=T
       res=i
print(res)