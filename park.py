import sys
from collections import deque
sys.setrecursionlimit(128 * 10**5)

C = [(-1, 0), (1, 0), (0, -1), (0, 1)]


N, M = map(int, input().split())

path = []


for _ in range(N):
    row = list(input())
    path.append(row)


visited = [[-1] * M for _ in range(N)]

visited[0][0] = 0

start = end = None


for i in range(N):
    for j in range(M):
        if path[i][j] == 'E':
            start = (i, j)
        elif path[i][j] == 'X':
            end = (i, j)


def bfs(path, visited, start, end):
    q = deque([start])
    while q:
        i, j = q.popleft()
        if (i, j) == end:
            return visited[i][j]
        for di, dj in C:
            next_i, next_j = i + di, j + dj
            if 0 <= next_i < N and 0 <= next_j < M and path[next_i][next_j] != '#' and visited[next_i][next_j] == -1:
                visited[next_i][next_j] = visited[i][j] + 1
                q.append((next_i, next_j))
    return -1


print(bfs(path, visited, start, end))
