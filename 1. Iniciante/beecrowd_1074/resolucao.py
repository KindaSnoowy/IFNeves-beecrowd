# Questão 1074 - Par ou Ímpar - Nível 2
n = int(input())
numeros = [int(input()) for i in range(n)]
for j in numeros:
  x = ""
  if j == 0:
    x +="NULL"
  if j != 0:
   if j % 2 != 0:
    x+= "ODD"
   if j % 2 == 0:
    x+= "EVEN"
   if j > 0:
    x+= " POSITIVE"
   if j < 0:
    x+= " NEGATIVE"
  print(x)
