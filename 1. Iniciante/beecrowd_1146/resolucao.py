# Questão 1146 - Sequências Crescentes - Nível 3
fim_do_prorama = False
while (fim_do_prorama == False):
  n = int(input())
  texto = ""
  if n == 0:
    fim_do_prorama = True
    break
  for i in range(1, n + 1):
    numero = str(i)
    texto += f"{numero} "
  texto = texto.strip()
  print(texto)
