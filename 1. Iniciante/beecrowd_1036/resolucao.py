# Questão 1036 - Fórmula de Bhaskara - Nível 3
a , b , c = input().split()
a , b , c = float(a) , float(b) , float(c)
d = ((b ** 2) - (4 * a * c))
if (d >= 0) and (a != 0):
  xone = ( -1 * b + (d ** (1/2))) / (2 * a)
  xtwo = (-1 * b - (d ** (1/2))) / (2 * a)
  print(f'''R1 = {xone:.5f}
R2 = {xtwo:.5f}''')
else:
  print("Impossivel calcular")
