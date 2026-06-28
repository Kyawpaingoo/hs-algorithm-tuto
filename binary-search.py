# arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# def binary_search(arr, key):
#     l = 0
#     r = len(arr)
#     while r - l > 1:
#         m = (l + r) // 2
#         if arr[m] <= key:
#             l = m
#         else:
#             r = m
#     if arr[l] == key:
#         return l
#     return -1

# print(binary_search(arr, 5))

N, M = map(int, input().split())
arr = list(map(int, input().split()))
arr.sort()


def find_small(arr, key):
    l = -1
    r = len(arr)
    while r - l > 1:
        m = (l + r) // 2
        if arr[m] < key:
            l = m
        else:
            r = m
    return r


def find_big(arr, key):
    l = -1
    r = len(arr)
    while r - l > 1:
        m = (l + r) // 2
        if arr[m] <= key:
            l = m
        else:
            r = m
    return r

for _ in range(M):
    l, r = map(int, input().split())
    left = find_small(arr, l)
    right = find_big(arr, r)
    res = right - left
    print(res)
