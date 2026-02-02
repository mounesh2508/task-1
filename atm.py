bal = int(input())
amt = int(input())

if amt % 100 != 0:
    print("Invalid Amount")
elif amt > bal:
    print("Insufficient Balance")
elif bal - amt < 500:
    print("Minimum Balance Required")
else:
    print("Withdrawal Successful")
