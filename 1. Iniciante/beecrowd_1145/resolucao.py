# Questão 1145 - Sequência Lógica 2 - Nível 2
x , y = map(int,input().split())
j = 0
texto = ""

for i in range(1,y+1):
  numero = str(i)
  texto += f"{numero} "
  j += 1 
  if j == x:
    texto = texto.strip()
    print(texto)
    j = 0
    texto = ""
