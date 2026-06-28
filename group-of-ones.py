length = int(input())
arr = list(map(int, input().split()))

count = 0
group = []

for i in range(len(arr)):
    if arr[i] == 1:
        count += 1
    else:
        group.append(count)
        count = 0

    if count > 0:
        group.append(count)

print(max(group))