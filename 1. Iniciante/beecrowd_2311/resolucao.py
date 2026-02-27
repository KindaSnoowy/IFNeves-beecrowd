# Questão 2311 - Saltos Ornamentais - Nível 2
casos_teste = int(input())
for teste in range(casos_teste):
  nome = input()
  peso = float(input())
  notas = [float(k) for k in input().split()]
  print(f'{nome} {(sum(notas) - min(notas) - max(notas)) * peso:.2f}')

