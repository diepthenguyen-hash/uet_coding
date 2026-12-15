a= list(map(int, input().split()))
res = {'positives':0, 'negatives':0, 'zeros':0}
for i in a:
    if i>0:
       res['positives']+=1
    elif i<0:
       res['negatives']+=1 
    else:
       res['zeros']+=1
print(res)