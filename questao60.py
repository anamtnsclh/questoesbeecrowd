while True:
    try:
        M, N = map(int, input().split())
        if M <= 0 or N <= 0:
            break
        if M > N:
            M, N = N, M
        soma = 0
        for i in range(M, N + 1):
            print(i, end=' ')
            soma += i
        print(f"Sum={soma}")
    except EOFError:
        break
