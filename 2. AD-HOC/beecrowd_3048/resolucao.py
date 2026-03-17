# Questão 3048 - Sequência Secreta - Nível 1
n = int(input())
sequencia = [int(input()) for i in range(n)]
numeros_marcados = 1
for j in range(0,n-1):
  if sequencia[j] != sequencia[j+1]:
    numeros_marcados +=1 
print(numeros_marcados)
