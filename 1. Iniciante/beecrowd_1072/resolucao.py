# Questão 1072 - Intervalo 2 - Nível 1
entre = 0
fora = 0
n = int(input())
numeros = [int(input()) for i in range(n)]
for j in numeros:
  if 20 >= j >= 10:
    entre += 1
  else:
    fora +=1
print(f'''{entre} in
{fora} out''')
