# Questão 1177 - Preenchimento de Vetor II - Nível 1
numeros = []
t = int(input())
for indice in range(0,1000):
  for i in range(0,t):
    numeros.append(i)
  print(f"N[{indice}] = {numeros[indice]}")

