# Questão 1045 - Tipos de Triângulos - Nível 4
n = list(map(float , input().split()))
n.sort(reverse = True)
a , b , c = n[0] , n[1] , n[2]

if a >= (b + c):
  print("NAO FORMA TRIANGULO")
else:
  if ((a)**2) == ((b)**2) + ((c)**2):
    print("TRIANGULO RETANGULO")
  if ((a)**2) > ((b)**2) + ((c)**2):
    print("TRIANGULO OBTUSANGULO")
  if ((a)**2) < ((b)**2) + ((c)**2):
    print("TRIANGULO ACUTANGULO")
  if (a == b == c): 
    print("TRIANGULO EQUILATERO")
  elif (a == b) or (a == c) or (b == c):
    print("TRIANGULO ISOSCELES")
