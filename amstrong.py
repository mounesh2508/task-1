n = int(input())
temp = n
s = 0
while temp:
    d = temp % 10
    s += d ** 3
    temp //= 10
print("Armstrong" if s == n else "Not Armstrong")
