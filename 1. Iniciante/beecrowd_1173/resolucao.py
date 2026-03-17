# Questão 1173 - Preenchimento de Vetor I - Nível 1
n = int(input())
for i in range(0,10):
  if i != 0:
    n *=2
  print(f"N[{i}] = {n}")
