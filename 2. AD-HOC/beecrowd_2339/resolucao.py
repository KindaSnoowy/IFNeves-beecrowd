# Questão 2339 - Aviões de Papel - Nível 1
competidores, folhas, quantidade_a_receber = map(int,input().split())
print('S' if folhas // quantidade_a_receber >= competidores else 'N')
