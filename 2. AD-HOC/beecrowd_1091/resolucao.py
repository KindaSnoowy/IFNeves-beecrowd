# Questão 1091 - Divisão da Nlogônia - Nível 1
fim_do_programa = False
while (fim_do_programa == False):
  consultas = int(input())
  if consultas == 0:
    fim_do_programa == True
    break
  xraiz , yraiz = map(int,input().split())
  while (consultas > 0):
    resposta = ""
    x , y = map(int,input().split())
    if (x > xraiz) and (y > yraiz):
      resposta += "NE"
    elif (x < xraiz) and (y > yraiz):
      resposta += "NO"
    elif (x < xraiz) and (y < yraiz):
      resposta += "SO"
    elif (x > xraiz) and (y < yraiz):
      resposta += "SE"
    else:
      resposta += "divisa"
    print(resposta)
    consultas -= 1

