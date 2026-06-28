N = int(input())
gears = list(map(int, input().split()))


def gcd(a, b):
    if a == 0:
        return b
    return gcd(b % a, a)


def lcm(a, b):
    return a * b // gcd(a, b)


def solve(n, arr):
    total_lcm = arr[0]
    for i in range(1, n):
        total_lcm = lcm(total_lcm, arr[i])
    return total_lcm // arr[0]


print(solve(N, gears))
