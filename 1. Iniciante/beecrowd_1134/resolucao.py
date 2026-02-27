# Questão 1134 - Tipo de Combustível - Nível 1
alcool = 0
gasolina = 0
diesel = 0
fim_do_programa = False


while (fim_do_programa == False):
  n = int(input())
  if n == 1:
    alcool +=1 
  elif n == 2:
    gasolina +=1 
  elif n == 3:
    diesel +=1
  elif n == 4:
    fim_do_programa = True
  else:
    pass
print(f'''MUITO OBRIGADO
Alcool: {alcool}
Gasolina: {gasolina}
Diesel: {diesel}''')
