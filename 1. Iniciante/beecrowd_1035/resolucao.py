# Questão 1035 - Teste de Seleção 1 - Nível 2
a , b , c , d = input().split()
a , b , c , d = int(a) , int(b) , int(c) , int(d)
cd = c + d
ab = a + b
if (b > c) and (d > a) and (cd > ab) and (cd >= 0) and (a % 2 == 0):
    print("Valores aceitos")
else:
  print("Valores nao aceitos")
