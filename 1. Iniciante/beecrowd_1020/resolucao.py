# Questão 1020 - Idade em Dias - Nível 2
x = int(input())
ano = x // 365
x = x - ano * 365
mes = x // 30
x = x - mes * 30
dia = x 
print(f'''{ano} ano(s)
{mes} mes(es)
{dia} dia(s)''')
