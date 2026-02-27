# Questão 1101 - Sequência de Números e Soma - Nível 4
parar = False

while (parar == False):
  resposta = ""
  soma = 0
  numeros = list(map(int, input().split()))
  numeros.sort()
  m , n = numeros[0] , numeros [1]
  if (m <= 0) or (n <= 0):
    parar == True
    break
  for i in range(m,n+1):
    resposta += f"{i} "
    soma += i
  print(f"{resposta}Sum={soma}")

