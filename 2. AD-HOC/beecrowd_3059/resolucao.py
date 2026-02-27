# Questão 3059 - Pares de Números - Nível 2
tamanho_lista, soma_minima, soma_maxima = map(int,input().split())
intervalo = range(soma_minima, soma_maxima + 1)
numeros = [int(k) for k in input().split()]

resposta = 0
for numero_base in range(0,tamanho_lista):
    for numero_soma in range(numero_base+1,tamanho_lista):
        if (numeros[numero_base] + numeros[numero_soma]) in intervalo:
            resposta += 1
print(resposta)
