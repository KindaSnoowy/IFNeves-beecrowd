# Questão 1017 - Gasto de Combustível - Nível 1
t = input()
v = input()
t , v = int(t) , int(v)
d = t * v 
gasto = float(d) / 12
print(f"{gasto:.3f}")
