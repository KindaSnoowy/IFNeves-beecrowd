# Questão 1866 - Conta - Nível 1
testes = int(input())

while testes > 0:
    numero = int(input())
    print(1 if numero % 2 != 0 else 0)
    testes -= 1
