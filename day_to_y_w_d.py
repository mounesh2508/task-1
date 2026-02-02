t_d=int(input())
y=t_d//365
w=(t_d%365)//7
d=(t_d%365)%7
print(y,"years",w,"weeks",d,"days")