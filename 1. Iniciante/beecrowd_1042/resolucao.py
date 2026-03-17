# Questão 1042 - Sort Simples - Nível 2
lista = list(map(int , input().split()))
reserva = lista.copy()
lista.sort()
for numero in lista:
  print(numero)
print()
for i in reserva:
  print(i)
