# Questão 1158 - Soma de Ímpares Consecutivos III - Nível 1
n = int(input())
numeros = [input().split() for i in range(n)]
# 3 , 5 , 7 , 9 , 11
# 3 = 2 numero impar
# 11 = 6 numero impar
# posicao = (y + 1) / 2
for numero in numeros:
  x,y = int(numero[0]) , int(numero[1])
  if x % 2 == 0:
    posicao_inicial = (x + 2) / 2
  else:
    posicao_inicial = (x + 1) / 2
    
  posicao_final = posicao_inicial + y 
  soma = 0
  for j in range(int(posicao_inicial),int(posicao_final)):
    numero = (2 * j) - 1
    soma += numero
  print(soma)
