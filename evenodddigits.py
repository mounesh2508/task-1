n = abs(int(input()))
even = odd = 0
while n:
    if (n % 10) % 2 == 0:
        even += 1
    else:
        odd += 1
    n //= 10
print(even, odd)
