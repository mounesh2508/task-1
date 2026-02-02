amount=int(input())
membership=input("Membership(yes/no):")
if amount>=3000:
    if membership=='yes':
        discount=amount*0.3
    else:
        discount=amount
