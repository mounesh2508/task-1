u = int(input())
if u <= 100:
    bill = u * 1
elif u <= 200:
    bill = 100 + (u - 100) * 2
else:
    bill = 300 + (u - 200) * 3
print(bill)
