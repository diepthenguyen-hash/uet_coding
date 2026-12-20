s= input()
tem=""
for i in s:
    if i.isdigit():
       tem+=i
    else:
       tem+=""
num=[int(x) for x in tem.split()]
if num:
    tong=sum(num)
    trungbinh=tong / len(num)
    print("Tổng:", tong)
    print("Trung bình:", trungbinh)
else:
    print("Không có số nào")