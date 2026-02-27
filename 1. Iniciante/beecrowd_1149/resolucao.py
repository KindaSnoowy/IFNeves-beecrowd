# Questão 1149 - Somando Inteiros Consecutivos - Nível 1
numeros = list(map(int,input().split()))
a = 0
n = 0
soma = 0
for i in numeros:
  if i == numeros[0]:
    a = i
  else:
    if i > 0:
      n = i
for j in range(0,n):
  soma += a + j 
print(soma)
