# Questão 1943 - Top N - Nível 1
numeros = [1, 3, 5, 10, 25, 50, 100]
numero = int(input())
for i in range(0, len(numeros) - 1):
    if numero in range(numeros[i], numeros[i + 1] + 1):
        resposta = "Top "
        print(
            resposta + str(numeros[i + 1])
            if numero > numeros[i]
            else resposta + str(numeros[i])
        )
        break

