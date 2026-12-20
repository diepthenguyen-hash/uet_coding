import sys
s= sys.stdin.read()
tem=""
for i in s:
    if i.isdigit():
       tem+=i
    else:
        tem+=" "
num=[int(x) for x in tem.split()]
if num:
    tong=sum(num)    
    if tong % len(num)==0:
       trungbinh=tong // len(num)
    else:
        trungbinh=tong/len(num) 
    print(tong, trungbinh)
    
else:
    print("Không có số nào")