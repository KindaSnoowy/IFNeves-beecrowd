# Questão 1174 - Seleçao em Vetor I - Nível 3
numeros = [float(input()) for i in range(100)]
indice = []
k = 0
while (k < 100):
  indice.append(k)
  k +=1

for numero in indice:
  if numeros[numero] <= 10:
    print(f"A[{numero}] = {numeros[numero]}")
