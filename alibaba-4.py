N = int(input())
costs = list(map(int, input().split()))

def solve(arr):
    S = sum(arr)

    if S % 2 != 0:
        print("NO")
        return 

    target = S // 2
    d = [False] * (target + 1)
    d[0] = True

    for c in arr:
        if c > target:
            continue
        for i in range(target, c - 1, -1):
            if d[i - c]:
                d[i] = True
    if d[target]:
        print("YES")
    else:
        print("NO")

solve(costs)


    