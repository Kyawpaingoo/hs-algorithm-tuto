def can_solve(arr, m, D):
    count = 1
    last = arr[0]
    for i in range(1, len(arr)):
        if arr[i] - last >= D:
            count += 1
            last = arr[i]
            if count >= m:
                return True
    return False

def solve():
    N, M = map(int, input().split())
    arr = list(map(int, input().split()))
    arr.sort()
    l = 0
    r = arr[N - 1] - arr[0] # possbile maximum distance
    while r - l > 1:
        m = (l + r) // 2
        if can_solve(arr, M, m):
            l = m
        else:
            r = m
    print(l)
    
solve()