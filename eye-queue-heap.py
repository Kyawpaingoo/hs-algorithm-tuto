from heapq import heappush, heappop

n = int(input())

h = []

for i in range(n):
    data = input().split()
    if data[0] == '+':
        heappush(h, (-int(data[2]), int(data[1])))
    else:
        res = heappop(h)
        print(res[1])
