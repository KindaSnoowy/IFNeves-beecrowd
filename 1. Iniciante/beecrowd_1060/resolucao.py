# Questão 1060 - Números Positivos - Nível 1
numeros = []
i = 0
y = 0
while i < 6:
  x = float(input())
  numeros.append(x)
  i += 1
for j in range(6):
  if numeros[j] > 0:
    y +=1
print(f"{y} valores positivos")
    
