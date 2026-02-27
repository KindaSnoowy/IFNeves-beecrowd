# Questão 1043 - Triângulo - Nível 2
numeros = list(map(float , input().split()))
numeros.sort(reverse = True)
a , b , c = numeros[0] , numeros[1] , numeros[2]
bc = b + c
if (bc) > a:
  resposta = b + c + a
  print(f"Perimetro = {resposta:.1f}")
else:
  resposta = ((a + b) * c) / 2
  print(f"Area = {resposta:.1f}")
