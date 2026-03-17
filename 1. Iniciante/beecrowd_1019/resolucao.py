# Questão 1019 - Conversão de Tempo - Nível 1
x = int(input())
horas = x // 3600
x = x - horas * 3600
minutos = x // 60 
x = x - minutos * 60 
segundos = x 
print(f"{horas}:{minutos}:{segundos}")
