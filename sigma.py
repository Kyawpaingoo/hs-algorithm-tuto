from time import time

# set the following flag to True to estimate execution time
#
# Exact execution time on you device may be different
# from one on Yandex contest platform!
#
# The flag MUST be False when you are submitting your solution!
estimate_execution_time = False

# Fixed parameters of quantum process:
quantum_a = 7**5
quantum_m = 2**31 - 1


def analyze_trimpazation(n, m, q0):
    '''
    This function generates data with given parameters
    and calculates desired Y value.

    You need to modify it to make it execute faster.
    You can check your progress using estimate_execution_time flag
    at the top of the file.
    '''
    m_div2 = m // 2
    q = q0

    a = [0] * m
    a[q % m] += 1

    for i in range(n - 1):
        q = ((q * quantum_a) % quantum_m)
        a[q % m] += 1

    res = 0 
    pos = 1
    
    for i in range(m):
        v = i - m_div2
        c = a[i]
        for j in range(c):
            res += pos * v
            pos += 1

    return res


if __name__ == '__main__':
    N, M, q0 = map(int, input().split())
    print(analyze_trimpazation(N, M, q0))
