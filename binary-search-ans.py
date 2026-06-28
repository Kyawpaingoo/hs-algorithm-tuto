N, x, y = map(int, input().split())

def calculateCopies(T, x, y):
    return (T // x) + (T // y)

def min_value(N, x, y):
    l = 0
    r = N * min(x, y)
    while r - l > 1:
        m = (l + r) //2
        if calculateCopies(m, x, y) >= N:
            r = m
        else:
            l = m
    
    return r

print(min_value(N, x, y))