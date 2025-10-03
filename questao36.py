#QUESTAO10
nome=input()
salario_fixo=float(input())
total_vendas=float(input())
comissao=total_vendas * 0.15
total_receber=salario_fixo + comissao
print("TOTAL = R$ {:.2f}".format(total_receber))