# Questão 1098 - Sequencia IJ 4 - Nível 2
# variaveis
i = 0
j = 10
contador = 3
k = 0
i_lista = []
j_lista = []
#contador pra fazer os calculos da questão
while (i < 21):
  i_lista.append(i / 10)
  j_lista.append(j / 10)
  if contador != 1:
    j += 10 
    contador -=1
  else:
    contador += 2 
    i += 2 
    j -=18
    k +=1
#printar os numeros especificos sem a virgula   
for n in range(0,33):
  pegarUltimaLetra = str(i_lista[n])
  if pegarUltimaLetra[2:] == "0":
    inteiroI = int(i_lista[n])
    inteiroJ= int(j_lista[n])
    i_lista[n] = inteiroI
    j_lista[n] = inteiroJ
  print(f"I={i_lista[n]} J={j_lista[n]}")
