# Questão 1154 - Idades - Nível 1
fim_do_programa = False
q = 0
soma = 0

while (fim_do_programa == False):
  n = float(input())
  if (n < 0):
    fim_do_programa = True 
    break 
  else:
    soma += n 
    q += 1 
print(f"{soma / q:.2f}")
