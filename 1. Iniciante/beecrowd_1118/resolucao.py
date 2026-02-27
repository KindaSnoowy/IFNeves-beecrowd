# Questão 1118 - Várias Notas Com Validação - Nível 3
parar = False
numero_negativo = True
soma = 0
contador = 0
parada = False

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
    parada = True
  
  while (parada == True):
    parar = False
    numero_negativo = True
    soma = 0
    contador = 0
    parada = False

    resposta = input("novo calculo (1-sim 2-nao)\n")
    if resposta == "1":
      parada = False
    elif resposta == "2":
      parada = False
      parar = True
    else:
      parada = True
