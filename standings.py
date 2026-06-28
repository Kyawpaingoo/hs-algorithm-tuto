N = int(input())

student_list = []
id_list = []


for _ in range(N):
    id, score, name = input().split()
    student_list.append([int(id), int(score), name])


def sort(arr):
    for i in range(1, N):
        key = arr[i]
        key_score = (key[1], -key[0])
        j = i - 1

        while j >= 0 and key_score < (arr[j][1], -arr[j][0]):
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

    for i in reversed(arr[-3:]):
        print(i[2])

    for i in reversed(range(N)):
        id_list.append(arr[i][0])
    print(*id_list)


sort(student_list)