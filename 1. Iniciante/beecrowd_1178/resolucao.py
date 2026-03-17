# Questão 1178 - Preenchimento de Vetor III - Nível 2
numeros_divididos = []
x = float(input())
for i in range(0,100):
  numeros_divididos.append(x)
  x /= 2
  print(f"N[{i}] = {numeros_divididos[i]:.4f}")
