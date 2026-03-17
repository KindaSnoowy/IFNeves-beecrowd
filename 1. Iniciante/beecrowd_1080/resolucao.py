# Questão 1080 - Maior e Posição - Nível 2
lista = [int(input()) for i in range(0,100)]
lista_copia = lista.copy()
lista_copia.sort(reverse = True)

mahor = 0
posição = 0

for k in range(-1,99):
  if lista[k + 1] == lista_copia[0]:
    mahor = lista[k + 1]
    posição = k + 2
print(mahor)
print(posição)
