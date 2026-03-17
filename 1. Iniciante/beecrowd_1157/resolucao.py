# Questão 1157 - Divisores I - Nível 1
n = int(input())
for i in range(n,0,-1):
  if n % i == 0:
    print(n // i)
  else:
    pass
