# Questão 1066 - Pares, Ímpares, Positivos e Negativos - Nível 1
numeros_pares=0
numeros_impares=0
numeros_p=0
numeros_i=0
numeros = [int(input()) for x in range(5)]

for i in numeros:
  if i % 2 == 0:
    numeros_pares +=1 
  elif i % 2 != 0:
    numeros_impares +=1
  if i > 0:
    numeros_p +=1
  elif i < 0 :
    numeros_i +=1 
print(f"{numeros_pares} valor(es) par(es)")
print(f"{numeros_impares} valor(es) impar(es)") 
print(f"{numeros_p} valor(es) positivo(s)")
print(f'{numeros_i} valor(es) negativo(s)')
