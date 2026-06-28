W, N = map(int, input().split())
ws = list(map(int, input().split()))
cs = list(map(int, input().split()))

d = [[0] * (W + 1) for i in range(N + 1)]
for i in range(1, N + 1):
    for w in range(1, W + 1):
        if ws[i - 1] > w:
            d[i][w] = d[i - 1][w]
        else:
            d[i][w] = max(d[i - 1][w],
                          d[i - 1][w - ws[i - 1]] + cs[i - 1])

i = N 
w = W

arr = []
while i > 0 and w > 0:
    if d[i - 1][w] != d[i][w]:
        arr.append(i)
        w -= ws[i - 1]
    i -= 1

print(d[N][W])
print(len(arr))
print(*arr)
