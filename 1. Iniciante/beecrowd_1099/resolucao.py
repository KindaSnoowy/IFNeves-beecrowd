# Questão 1099 - Soma de Ímpares Consecutivos II - Nível 1
n = int(input())
m = [input().split() for i in range(n)]
numeros = []
#Meu Deus do céu que coisa horrivel o Python não sabe fazer sort com numeros em int >:( 
for x in m:
  numerosOrganizados = []
  a , b = int(x[0]) , int(x[1])
  numerosOrganizados.append(a)
  numerosOrganizados.append(b)
  numerosOrganizados.sort()
  numeros.append(numerosOrganizados)

for k in numeros:
  soma = 0
  y , z = k[0] , k[1]
  for p in range(y+1,z):
    if p % 2 != 0:
      soma += p
  print(soma)
