# TODO: Nếu n chưa dương, tiếp tục đọc bằng input().
# TODO: Kiểm tra số dương đầu tiên có nguyên tố không; in True hoặc False.
x=int(input())
def nsnd(x):
    if x>0:
       return x
       for i in range(1,x):
           if x%i!=0:
              return True
           else:
              return False
print(nsnd(x))