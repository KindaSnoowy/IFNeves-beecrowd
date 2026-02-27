# Questão 1179 - Preenchimento de Vetor IV - Nível 2
pares = []
impares = []
contador = 0
def pegar_valores_da_lista(lista):
    tamanho = 5
    if len(lista) < 5:
         tamanho = len(lista)
    for i in range(0,tamanho):
        if lista[i] % 2 == 0:
            print(f'par[{i}] = {pares[i]}')
        else:
            print(f'impar[{i}] = {impares[i]}')
    lista = lista[5:]

while contador < 15:
    numero = int(input())
    if numero % 2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)
    if len(pares) == 5:
        pegar_valores_da_lista(pares)
        pares = pares[5:]
    if len(impares) == 5:
        pegar_valores_da_lista(impares)
        impares = impares[5:]
    if contador == 14:
        while len(impares) != 0:
            pegar_valores_da_lista(impares)
            impares = impares[5:]
        while len(pares) != 0:
            pegar_valores_da_lista(pares)
            pares = pares[5:]
    contador +=1
            
    
            
