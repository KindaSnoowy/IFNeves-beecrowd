# Questão 1094 - Experiências - Nível 3
n = int(input())

informacao = [input() for i in range(n)]
def informacoes(texto):
  numeros = []
  tipos = []
  C = 0
  R = 0
  S = 0
  for k in texto:
    j = len(k)
    ultima_letra = k[j-1:]
    tipos.append(ultima_letra)
    numero = float(k[0:j-1])
    numeros.append(numero)
  for g in range(0,n):
    if tipos[g] == "C":
      C += numeros[g]
    elif tipos[g] == "R":
      R += numeros[g]
    else: 
      S += numeros[g]
  total = C + R + S
  print(f'''Total: {total:.0f} cobaias
Total de coelhos: {C:.0f}
Total de ratos: {R:.0f}
Total de sapos: {S:.0f}
Percentual de coelhos: {(C * 100) / total:.2f} %
Percentual de ratos: {(R * 100)/ total:.2f} %
Percentual de sapos: {(S * 100) / total:.2f} %''')
informacoes(informacao)
