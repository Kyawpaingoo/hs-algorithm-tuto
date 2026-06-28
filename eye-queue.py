# This is input template for W3.C EyeQueue problem.

import sys
from collections import deque

if __name__ == '__main__':
    # Uncomment these lines to use file input/output:
    sys.stdin = open('input.txt', 'r')
    sys.stdout = open('output.txt', 'w')

    N = int(input())

    # stores = [deque() for _ in range(N)]
    L = [deque() for _ in range(N)]
    R = [deque() for _ in range(N)]
    size = [0] * N

    out = []
    # for i, q in enumerate(stores):
    #     print(f"Index: {i}, Deque object: {q}")
    
    # here comes initialization code if needed

    for line in sys.stdin:
        cmd = line.split()
        event = cmd[0]
        
        if event == '#':
            break
        store_id = int(cmd[1]) if len(cmd) > 1 else None
        customer_id = int(cmd[2]) if len(cmd) > 2 else None

        left, right = L[store_id], R[store_id]
        n = size[store_id]
        
        if event == '+':
            # Your code goes here
            right.append(customer_id)
            if n % 2 == 0:
                left.append(right.popleft())
            size[store_id] = n + 1
            pass
        elif event == '!':
            # Your code goes here
            if n % 2 == 0:
                left.append(customer_id)
            else:
                right.appendleft(customer_id)
            size[store_id] = n + 1
            pass
        elif event == '-':
            # Your code goes here
            current_customer = left.popleft()
            if n % 2 == 0:
                left.append(right.popleft())
            size[store_id] = n - 1
            print(current_customer)
            pass
        elif event == '?':
            # Your code goes here
            print(n)
            pass