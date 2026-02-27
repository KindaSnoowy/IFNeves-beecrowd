# Questão 1021 - Notas e Moedas - Nível 6
x = float(input())

x *= 100

notas = [10000 , 5000 ,2000 ,1000 , 500 ,200]
moedas = [100 , 50 , 25 , 10 , 5 , 1]

print("NOTAS:")
for nota in notas:
  q = int(x // nota)
  print(f"{q} nota(s) de R$ {nota / 100:.2f}")
  x -= q * nota

print("MOEDAS:")
for moeda in moedas:
  q = int(x // moeda)
  print(f"{q} moeda(s) de R$ {moeda / 100:.2f}")
  x -= q * moeda
