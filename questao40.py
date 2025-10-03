#questao13
A, B, C = map(int, input().split())
def maior(x, y):
    return (x + y + abs(x - y)) // 2
maior_ab = maior(A, B)
maior_abc = maior(maior_ab, C)
print(f"{maior_abc} eh o maior")
