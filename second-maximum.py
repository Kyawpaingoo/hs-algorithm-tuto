x = int(input())
arr = list(map(int, input().split()))

# max = max(arr)
big_max = -1
second_max = -1

for i in range(x):
    if arr[i] > big_max:
        second_max = big_max
        big_max = arr[i]
    if arr[i] > second_max and arr[i] < big_max:
        second_max = arr[i]

print(second_max)

## alternative solution
# x = int(input())
# arr = list(map(int, input().split()))

# max = max(arr)
# second_max = -1

# for i in range(x):
#     if arr[i] > second_max and arr[i] < max:
#         second_max = arr[i]
# print(second_max)