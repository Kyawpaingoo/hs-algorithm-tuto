n = int(input())
x = list(map(int, input().split()))

x.sort()

d = [0] * n

d[0] = x[0]

d[1] = x[1] - x[0]

if n > 2:
    d[2] = x[2] - x[0]

for i in range(3, n):
    d[i] = min(d[i - 1], d[i - 2]) + (x[i] - x[i - 1])
    
print(d[n - 1])