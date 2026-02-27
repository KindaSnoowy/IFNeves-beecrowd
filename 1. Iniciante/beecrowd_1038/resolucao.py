# Questão 1038 - Lanche - Nível 1
precos = {'1': 4,
          '2': 4.5,
          '3': 5,
          '4': 2,
          '5': 1.5}
codigo, quantidade = input().split()
print(f'Total: R$ {precos[codigo] * int(quantidade):.2f}')
