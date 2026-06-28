import sys
from collections import deque

client_number = int(input())
service_mins = 20
queue = deque()
out = []

def cal_leftime(h, m, d):
    arrvial_time = h * 60 + m

    while queue and queue[0] <= arrvial_time:
        queue.popleft()
        
    if len(queue) <= d:
        if queue:
            finish_time = queue[-1] + service_mins
        else:
            finish_time = arrvial_time + service_mins
        queue.append(finish_time)
        left_time = finish_time 
    else:
        left_time = arrvial_time

    h, m = divmod(left_time, 60)
    return f'{h} {m}'

for _ in range(client_number):
    hour, min, impatience_degree = map(int, input().split())
    res = cal_leftime(hour, min, impatience_degree)
    out.append(res)
    
print('\n'.join(out))

