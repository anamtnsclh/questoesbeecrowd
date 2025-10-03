#1061
d1 = int(input().split()[1])
h1, m1, s1 = map(int, input().split(" : "))

d2 = int(input().split()[1])
h2, m2, s2 = map(int, input().split(" : "))

total1 = s1 + m1*60 + h1*3600 + d1*86400
total2 = s2 + m2*60 + h2*3600 + d2*86400

duracao = total2 - total1

dias = duracao // 86400
duracao %= 86400
horas = duracao // 3600
duracao %= 3600
minutos = duracao // 60
segundos = duracao % 60

print(f"{dias} dia(s)")
print(f"{horas} hora(s)")
print(f"{minutos} minuto(s)")
print(f"{segundos} segundo(s)")