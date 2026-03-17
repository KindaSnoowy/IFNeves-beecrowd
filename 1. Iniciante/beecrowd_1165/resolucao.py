# Questão 1165 - Número Primo - Nível 2
n = int(input())
numeros = [int(input()) for numero in range(n)]
for i in numeros:
  parametro = 0
  for j in range(1,i):
    if i % j == 0:
      parametro +=1 
  if parametro == 1:
    print(f"{i} eh primo")
  else:
    print(f"{i} nao eh primo")
