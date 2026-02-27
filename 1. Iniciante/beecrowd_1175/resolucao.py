# Questão 1175 - Troca em Vetor I - Nível 2
lista = [input() for j in range(20)]
lista_atualizada = []
for i in range(19,-1,-1):
  lista_atualizada.append(lista[i])
for j in range(0,20):
  print(f"N[{j}] = {lista_atualizada[j]}")
