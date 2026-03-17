# Questão 1156 - Sequência S II - Nível 2
soma = 1
for i in range(2,21): 
  soma += abs((2 * i) - 1) / (2 ** (i-1))
print(f"{soma:.2f}")
