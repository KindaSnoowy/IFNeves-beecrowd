# Questão 2791 - Feijão - Nível 1
copos_estado = [int(k) for k in input().split()]
for posicao,copo in enumerate(copos_estado):
    if copo == 1:
        print(posicao + 1)
        break
