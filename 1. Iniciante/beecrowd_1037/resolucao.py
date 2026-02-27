# Questão 1037 - Intervalo - Nível 3
x = float(input())
if (25 >= x >= 0):
  print("Intervalo [0,25]")
elif (50 >= x > 25):
  print("Intervalo (25,50]")
elif (75 >= x > 50):
  print("Intervalo (50,75]")
elif (100 >= x > 75):
  print("Intervalo (75,100]")
else:
  print("Fora de intervalo")
