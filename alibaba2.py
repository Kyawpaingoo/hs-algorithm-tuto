import sys

def solve():
    data = sys.stdin.buffer.read().split()
    idx = 0
    N = int(data[idx])
    idx += 1
    W = int(data[idx])
    idx += 1

    bunches = []
    for _ in range(N):
        c = int(data[idx])
        idx += 1
        w = int(data[idx])
        idx += 1
        bunches.append((c, w))

    def merge_sort(arr):
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        left = merge_sort(arr[:mid])
        right = merge_sort(arr[mid:])
        return merge(left, right)

    def merge(left, right):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            c1, w1 = left[i]
            c2, w2 = right[j]
            if w1 == 0 and w2 == 0:
                result.append(left[i])
                i += 1
            elif w1 == 0:
                result.append(left[i])
                i += 1
            elif w2 == 0:
                result.append(right[j])
                j += 1
            elif c1 * w2 >= c2 * w1:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    bunches = merge_sort(bunches)

    total_cost = 0
    remaining = W

    for c, w in bunches:
        if remaining <= 0:
            break
        if w == 0:
            total_cost += c
            continue
        if w <= remaining:
            total_cost += c
            remaining -= w
        else:
            total_cost += c * remaining // w
            remaining = 0

    print(total_cost)

solve()
