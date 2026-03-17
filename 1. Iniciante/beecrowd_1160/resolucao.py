# Questão 1160 - Crescimento Populacional - Nível 5
t = int(input())
inf = [input().split() for n in range(t)]
for numeros in inf:
  pA ,pB , cA , cB = int(numeros[0]) , int(numeros[1]) , float(numeros[2]) , float(numeros[3])
  anos = 1
  while (anos < 101):
    pA += int(((cA * pA) / 100)) 
    pB += int(((cB * pB) / 100))
    if pA > pB:
      break
    anos +=1
  if anos > 100:
    print("Mais de 1 seculo.")
  else:
    print(f"{anos} anos.")
'''
Eu fui burro nessa questão e eu percebi que eu tava fazendo completamente errado
Era pra eu somar a porcentagem do numero pelos anos e não fazer a multiplicação dessa
É fodah
'''


