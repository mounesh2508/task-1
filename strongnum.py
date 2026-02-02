n = int(input())
temp = n
s = 0
while temp:
    d = temp % 10
    fact = 1
    for i in range(1, d+1):
        fact *= i
    s += fact
    temp //= 10
print("Strong" if s == n else "Not Strong")
