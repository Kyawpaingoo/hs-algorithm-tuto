N = int(input())
sequence = list(map(int, input().split()))

sequence.sort(reverse=True)


for i in range(2, N):
    if sequence[i] != sequence[i - 2] % sequence[i - 1]:
        print(-1)
        break

else:
    print(sequence[0], sequence[1])
