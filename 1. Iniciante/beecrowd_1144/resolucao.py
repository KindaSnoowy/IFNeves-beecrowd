# Questão 1144 - Sequência Lógica - Nível 1
n = int(input())
x = 1
for i in range(n):
  print(f"{x ** 1} {x ** 2} {x ** 3}")
  print(f"{x ** 1} {(x ** 2) + 1} {(x ** 3) + 1}")
  x +=1
