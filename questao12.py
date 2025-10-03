#questao1047
h_inicial, m_inicial, h_final, m_final = map(int, input().split())
inicio = h_inicial * 60 + m_inicial
fim = h_final * 60 + m_final
if fim <= inicio:
    duracao = (fim - inicio) + 24 * 60
else:
    duracao = fim - inicio
horas = duracao // 60
minutos = duracao % 60
print(f"O JOGO DUROU {horas} HORA(S) E {minutos} MINUTO(S)")