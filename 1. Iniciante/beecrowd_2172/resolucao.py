# Questão 2172 - Evento - Nível 1
while True:
    aumento_exp, valor_exp = map(int,input().split())
    if aumento_exp == valor_exp == 0:
        break
    else:
        print(valor_exp * aumento_exp)
