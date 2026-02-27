# Questão 1150 - Ultrapassando Z - Nível 1
x = int(input())
z = 0
y = 0
b = 0
while (z <= x):
  z = int(input())
  if z <= x:
    pass
  else:
    break
while (y <= z):
  y += x 
  x += 1
  b += 1
print(b)
