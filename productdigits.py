n = abs(int(input()))
p = 1
while n:
    p *= n % 10
    n //= 10
print(p)
