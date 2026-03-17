# Questão 2159 - Número Aproximado de Primos - Nível 1
import math

numero = int(input())
minimo = numero / math.log(numero)
maximo = 1.25506 * minimo
print(f"{minimo:.1f} {maximo:.1f}")
