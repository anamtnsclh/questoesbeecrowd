#questao1042
valores = list(map(int, input().split()))
original = valores[:]
ordenados = sorted(valores)
for v in ordenados:
    print(v)
print()  
for v in original:
    print(v)