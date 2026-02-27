# Questão 1070 - Seis Números Ímpares - Nível 1
x = int(input())

if x % 2 != 0:
  l = -1
else:
  l = 0

for i in range(1,7 + l):
  if x % 2 != 0:
    print(x)
    x +=1
  if x % 2 == 0:
    n = x + (2 * i) - 1
    print(n)
