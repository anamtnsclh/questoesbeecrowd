#questao18
N = int(input())
print(N)
notas = [100, 50, 20, 10, 5, 2, 1]
restante = N
for nota in notas:
    quantidade = restante // nota
    print(f"{quantidade} nota(s) de R$ {nota},00")
    restante %= nota