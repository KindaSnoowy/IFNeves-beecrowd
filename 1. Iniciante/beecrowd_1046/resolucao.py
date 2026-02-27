# Questão 1046 - Tempo de Jogo - Nível 2
i , f = map(int , input().split())

if i > f:
  r = (24 + f) - i
elif f > i: 
  r = f - i 
elif i == f:
  r = 24
print(f"O JOGO DUROU {r} HORA(S)")
