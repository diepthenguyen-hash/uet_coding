a=float(input())
b=float(input())
c=float(input())
if a==0:
   if b==0:
      if c!=0:
         print("Vo nghiem")
      else:
         print("Vo so nghiem")
   else:
      X=-c/b
      print("Nghiem x =", f"{X:.2f}") 
else:
   delta=b**2-4*a*c
   X1=(-b-delta**0.5)/2*a
   X2=(-b+delta**0.5)/2*a
   print("Nghiem x1 =",f"{X1:.2f}", ",", "x2 =",f"{X2:.2f}")