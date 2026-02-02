n = int(input())
largest = second = -1
while n:
    d = n % 10
    if d > largest:
        second = largest
        largest = d
    elif largest > d > second:
        second = d
    n //= 10
print(second)
