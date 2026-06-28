K, N = map(int, input().split())
arr = list(map(int, input().split()))


def min_task(arr):
    
    max = 0
    count = 0
    for i in range(N - 1):
        min = i

        for j in range(i + 1, N):
            if arr[j] < arr[min]:
                min = j

        arr[i], arr[min] = arr[min], arr[i]

    for i in range(len(arr)):
        if(max + arr[i] <= K):
            max += arr[i]
            count += 1
    return count


print(min_task(arr))
