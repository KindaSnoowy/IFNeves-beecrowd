# Questão 1115 - Quadrante - Nível 1
parar = False
def quadrante(abscissas,ordenadas):
  if abscissas > 0 and ordenadas > 0:
    print("primeiro")
  elif abscissas < 0 and ordenadas > 0:
    print("segundo")
  elif abscissas < 0 and ordenadas < 0:
    print("terceiro")
  elif abscissas > 0 and ordenadas < 0:
    print("quarto")
while (parar == False):
  x , y = map(int,input().split())
  if (x == 0) or (y == 0):
    parar == True
    break
  quadrante(x,y)
