# Questão 1064 - Positivos e Média - Nível 2
numeros_positivos = 0
soma_dos_numeros = 0
numeros = [float(input()) for x in range(6)]

for i in numeros:
  if i > 0:
    numeros_positivos +=1
    soma_dos_numeros += i
print(f"{numeros_positivos} valores positivos")
print(f"{soma_dos_numeros / numeros_positivos:.1f}")
