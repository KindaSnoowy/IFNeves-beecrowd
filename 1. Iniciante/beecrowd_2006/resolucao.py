# Questão 2006 - Identificando o Chá - Nível 1
secreto = int(input())
escolhas = list(map(int , input().split()))
acertos = 0
for i in escolhas:
  if i == secreto:
    acertos +=1 
print(acertos)

