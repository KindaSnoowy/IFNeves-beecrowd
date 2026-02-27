# Questão 2401 - Calculadora - Nível 6
testes = int(input())

numero = 1
for _ in range(0,testes):
    n, operador = input().split()
    if operador == '*':
        numero *= int(n)
    else:
        numero /= int(n)
print(f'{numero:.0f}')
