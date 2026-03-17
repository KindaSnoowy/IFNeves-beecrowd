# Questão 1065 - Pares entre Cinco Números - Nível 1
numeros_pares = 0
n = [float(input()) for i in range(5)]
for x in n:
  if abs(x % 2) == 0:
    numeros_pares +=1
print(f"{numeros_pares} valores pares")
