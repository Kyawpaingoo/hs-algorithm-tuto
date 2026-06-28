n = int(input())
x = list(map(int, input().split()))

s = int(input())

def min_ignore(a, b):
    if a == None:
        return b
    if b == None:
        return a
    return min(a, b)

def min_coin(value, coins):
    d = [None] * (value + 1)
    d[0] = 0

    for i in range(1, value + 1):
        for j in range(len(coins)):
            coin = i - coins[j]
            if coin >= 0:
                d[i] = min_ignore(d[i], d[coin] + 1) 
                # print(d[i])
            else:
                continue
            
    return d[value]

print(min_coin(s, x))
    


    