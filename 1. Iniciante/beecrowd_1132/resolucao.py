# Questão 1132 - Múltiplos de 13 - Nível 1
numeros = [int(input()) for m in range(2)]
numeros.sort()
soma = 0
x , y = numeros[0] , numeros[1]
for i in range(x,y + 1):
  if i % 13 != 0:
    soma += i 
print(soma)
#Que engraçadinho Beecrowd colocando detalhes pequenos na questão para fazer eu tirar 100% de errado na questão
