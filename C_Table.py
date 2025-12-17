n,m,k = map(int, input().split())
column = (k-1) // n
row = (k-1) % n
number = row * m + column + 1
print(number)
