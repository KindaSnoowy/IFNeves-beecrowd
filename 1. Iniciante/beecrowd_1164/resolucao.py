# Questão 1164 - Número Perfeito - Nível 2
n = int(input())
numeros = [int(input()) for numero in range(n)]

for j in numeros:
  soma = 0
  for i in range(1,j):
    if (j % i) == 0:
      soma += i 
  if soma == j:
    print(f"{j} eh perfeito")
  else:
    print(f"{j} nao eh perfeito")
