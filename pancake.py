n, k = map(int, input().split())
arr = list(map(int, input().split()))

d = [[None] * (n + 1) for i in range(n + 1)]
d[0][0] = 0

for i in range(0, n + 1):
    for j in range(0, n + 1):
        if d[i][j] is None:
           continue

        for t in range(1, n - i + 1):
            candidate = d[i][j] + arr[t - 1]
            if d[i + t][j + 1] is None or candidate > d[i + t][j + 1]:
                d[i + t][j + 1] = candidate

if k < n or k > 2 * n:
    print("Impossible")
else:
    L = max(1, k - n)
    answer = None
    for j in range(L, n + 1):
        if d[n][j] is not None:
            if answer is None or d[n][j] > answer:
                answer = d[n][j]
    print(answer)
