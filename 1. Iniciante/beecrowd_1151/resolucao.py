# Questão 1151 - Fibonacci Fácil - Nível 2
n = int(input())
x = 0 
y = 1
soma = 1
resposta = ""
for i in range(0,n):
  if (i == 0):
    resposta += "0"
  if (i == 1) or (i == 2):
    resposta += " 1"
  elif i >= 3:
    x = soma - x 
    y = soma
    soma = x + y
    stringSoma = str(soma)
    resposta += f" {stringSoma}"
print(resposta)
