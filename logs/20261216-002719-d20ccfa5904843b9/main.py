name=input().strip()
sinh_nhat=input().strip()
current_year=int(input().strip())

birth_year=int(sinh_nhat.split('-')[-1])
age=current_year - birth_year

if age<0:
    print(f"Calculated age is negative ({age})!")
else:
    res={"name": name, "age": age}
    print(res)