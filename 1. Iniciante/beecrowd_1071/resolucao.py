# Questão 1071 - Soma de Impares Consecutivos I - Nível 2
x = int(input())
y = int(input())
soma = 0
numeros = []
for i in range(y + 1,x):
  if i % 2 != 0:
    soma += i
print(soma)
