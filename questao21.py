#1064
count = 0
soma = 0.0

for _ in range(6):
    num = float(input())
    if num > 0:
        count += 1
        soma += num

media = soma / count

print(f"{count} valores positivos")
print(f"{media:.1f}")
