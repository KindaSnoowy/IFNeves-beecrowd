# Questão 1113 - Crescente e Decrescente - Nível 1
parar = False
while (parar == False):
  n1 , n2 = map(int , input().split())
  if n1 == n2:
    parar == True
    break
  elif n1 > n2:
    print("Decrescente")
  elif n2 > n1:
    print("Crescente")
