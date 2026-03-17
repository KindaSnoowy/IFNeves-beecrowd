# Questão 1117 - Validação de Nota - Nível 1
parar = False
numero_negativo = True
soma = 0
contador = 0

while (parar == False):
  while (numero_negativo == True):
    n = float(input())
    if 10 >= n >= 0:
      numero_negativo = False
    else:
      print("nota invalida")
  soma += n
  contador +=1 
  if contador != 2:
    numero_negativo = True
  else:
    print(f"media = {soma / contador:.2f}")
    parar = True
