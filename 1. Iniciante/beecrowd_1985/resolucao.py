# Questão 1985 - MacPRONALTS - Nível 1
valores = {'1001': 1.5,
           '1002': 2.5,
           '1003': 3.5,
           '1004': 4.5,
           '1005': 5.5}

quantidade_produtos = int(input())
total = 0
while quantidade_produtos > 0:
    codigo, quantidade = input().split()
    total += valores[codigo] * int(quantidade)
    quantidade_produtos -= 1
print(f'{total:.2f}')
