# Questão 1176 - Fibonacci em Vetor - Nível 3
numeros_fibonacci = [0,1,1]
x = 0 
y = 1
soma = 1
for i in range(61):
  x = soma - x 
  y = soma 
  soma = x + y
  numeros_fibonacci.append(soma)
t = int(input())
numeros = [int(input()) for j in range(t)]
for numero in numeros:
  print(f"Fib({numero}) = {numeros_fibonacci[numero]}")
