import sys
input = sys.stdin.readline


def insertion_sort(arr, key_fn):
    n = len(arr)
    for i in range(1, n):
        current = arr[i]  
        current_key = key_fn(current)
        j = i - 1
        while j >= 0 and key_fn(arr[j]) > current_key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = current


def solve():
    n, s = map(int, input().split())
    apples = []
    for i in range(n):
        a, b = map(int, input().split())
        apples.append((a, b, i + 1))  

    beneficial = [x for x in apples if x[1] - x[0] > 0]  
    harmful    = [x for x in apples if x[1] - x[0] <= 0]  

    insertion_sort(beneficial, key_fn=lambda x: x[0])

    insertion_sort(harmful, key_fn=lambda x: -x[1])

    order = beneficial + harmful

    height = s
    for a, b, idx in order:
        height -= a
        if height <= 0:
            print(-1)
            return
        height += b

    print(*[idx for a, b, idx in order])


solve()