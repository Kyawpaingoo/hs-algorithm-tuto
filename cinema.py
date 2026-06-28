N = int(input())
Pairs = int(input())

people = []


def permutations(x, perm=None):
    if perm is None:
        perm = []
    if len(x) == 0:
        yield perm
    for i in range(len(x)):
        yield from permutations(x[:i] + x[i + 1:], perm + [x[i]])


def solve_seat(n, edges):
    knows = set()
    for a, b in edges:
        knows.add((a, b))
        knows.add((b, a))
    
    for perm in permutations(list(range(n))):
        is_valid = True
        for i in range(len(perm) - 1):
            if (perm[i], perm[i + 1]) not in knows:
                is_valid = False
                break
        if is_valid:
            print(*perm)
            return

    print("Impossible")


for i in range(Pairs):
    a, b = map(int, input().split())
    people.append((a, b))


solve_seat(N, people)