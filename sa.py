unit=int(input())
if unit<=100:
    charge=0
elif unit<=300:
    charge=(unit-100)*2
    if unit>200:
        charge=charge+50
else:
    charge=(200*2)+((unit-300)*5)+100
print("charges:",charge)

