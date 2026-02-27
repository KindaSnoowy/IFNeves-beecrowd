# Questão 1015 - Distância Entre Dois Pontos - Nível 1
import math
x1 , y1 = input().split()
x2 , y2 = input().split()
x1 , y1 , x2 , y2 = float(x1) , float (y1) , float(x2) , float(y2)
distancia = math.sqrt(math.pow(x2 - x1, 2) + math.pow(y2 - y1,2))
print(f"{distancia:.4f}")

