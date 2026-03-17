# Questão 2164 - Fibonacci Rápido - Nível 2
def fibonnaci(x):
    return (((1 + (5**0.5)) / 2) ** x - ((1 - (5**0.5)) / 2) ** x) / (5**0.5)


numero = int(input())
print(f"{fibonnaci(numero):.1f}")
