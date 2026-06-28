def counting_sort(x):
    N = len(x)
    M = max(x) + 1
    a = [0] * M
    print(a)
    for v in x:
        a[v] += 1
    res = []
    print(a)
    for i in range(M):
        for j in range(a[i]):
            
            res.append(i)
    return res

x = [0, 1, 0, 0, 2, 1, 0, 0, 2, 1]
print(counting_sort(x))