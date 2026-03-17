# Questão 1073 - Quadrado de Pares - Nível 1
x = int(input())
numeros = [i for i in range(1,x+1) if i % 2 == 0]
for j in numeros:
  print(f"{j}^2 = {j**2}")
