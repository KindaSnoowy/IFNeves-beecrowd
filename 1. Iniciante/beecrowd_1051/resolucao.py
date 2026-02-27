# Questão 1051 - Imposto de Renda - Nível 2
valor = float(input())

def isencao_de_renda(renda):
  x = 0
  if renda <= 2000.00:
    print("Isento")
  elif 3000 >= renda > 2000.00:
    x = (renda - 2000) * (8/100)
  elif 4500 >= renda > 3000:
    x = min((renda - 2000),1000) * (8/100) + (renda - 3000) * (18/100)
  else:
    x = min((renda - 2000),1000) * (8/100) + min((renda - 3000),1500) * (18/100) + (renda - 4500) * (28/100)
  if x != 0:
    print(f"R$ {x:.2f}")
isencao_de_renda(valor)
