# Questão 1116 - Dividindo X por Y - Nível 1
n = int(input())
numeros = [input().split() for i in range(n)]

for j in numeros:
  a , b = int(j[0]) , int(j[1])
  if b == 0:
    print("divisao impossivel")
  else:
    print(f"{a / b:.1f}")
