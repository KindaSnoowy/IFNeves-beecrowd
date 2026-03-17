# Questão 1159 - Soma de Pares Consecutivos - Nível 2
fim_do_programa = False 
while (fim_do_programa == False):
  x = int(input())
  if x == 0:
    fim_do_programa = True
    break
  if x % 2 == 0:
    posicao_inicial = x / 2
  else:
    posicao_inicial = (x + 1) / 2
  posicao_final = posicao_inicial + 5
  soma = 0
  for i in range(int(posicao_inicial),int(posicao_final)):
    numero = 2 * i 
    soma += numero
  print(soma)
