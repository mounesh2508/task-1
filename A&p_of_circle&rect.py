a=int(input("enter 1 for rectangle, 2 for circle"))
if a==1:
    l=int(input("enter length:"))
    b=int(input("enter breadth:"))
    area=l*b
    p=2*(l+b)
    print("area",area,"perimeter",p)
else:
    r=int(input("enter radius"))
    c=2*3.14*r
    print(c)


