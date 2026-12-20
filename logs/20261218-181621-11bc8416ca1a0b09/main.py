a=list(map(int, input(),split()))
cacsorieng=set(a)
canxoa=0
for i in cacsorieng:
    lan=a.acount(i)
    if lan>i:
       canxoa= canxoa+(lan-i)
    elif lan<i:
       canxoa= canxoa+lan
print(canxoa)