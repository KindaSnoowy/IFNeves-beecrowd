# Questão 2455 - Gangorra - Nível 1
numeros = [int(k) for k in input().split()]
crianca_esquerda = numeros[0] * numeros[1]
crianca_direita = numeros[2] * numeros[3]

if crianca_esquerda < crianca_direita:
    resposta = 1
elif crianca_esquerda > crianca_direita:
    resposta = -1
else:
    resposta = 0
print(resposta)
