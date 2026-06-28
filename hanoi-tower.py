def hanoi(n, src, dst):
    aux = 6 - src - dst
    if n == 1:
        print(src, dst)
    else:
        hanoi(n-1, src, aux)
        print(n, src, dst)
        hanoi(n-1, aux, dst)
        
hanoi(4, 1, 3)