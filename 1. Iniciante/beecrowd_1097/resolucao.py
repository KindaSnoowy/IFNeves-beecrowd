# Questão 1097 - Sequencia IJ 3 - Nível 1
i = 1 
j = 7
k = 0
while (i <= 9):
  print(f"I={i} J={j}")
  if j != (5 + k):
    j -=1 
  else:
    i += 2
    k +=2
    j += 4



