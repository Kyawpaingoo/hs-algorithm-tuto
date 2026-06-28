import sys
sys.setrecursionlimit(128 * 10**5)


N, M = map(int, input().split())
G = [[] for i in range(N)]


for i in range(M):
    v, u = map(int, input().split())
    G[v].append(u)
    G[u].append(v)

visted = [0 for i in range(N)]


def dfs(v, c):
    visted[v] = c
    for u in G[v]:
        if not visted[u]:
            dfs(u, c)


count = 0


for i in range(N):
    if not visted[i]:
        count += 1
        dfs(i, count)
        

answer = [[] for i in range(count)]


for i in range(N):
    answer[visted[i] - 1].append(i)


print(count)

for c in answer:
    print(len(c))
    print(*c)
