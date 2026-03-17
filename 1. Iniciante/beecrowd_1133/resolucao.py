# Questão 1133 - Resto da Divisão - Nível 3
numeros = [int(input()) for m in range(2)]
numeros.sort()
x , y = numeros[0] , numeros[1]

for i in range(x + 1,y):
  if (i % 5 == 2) or (i % 5 == 3):
    print(i)
