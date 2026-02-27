# Questão 1858 - A Resposta de Theon - Nível 2
numero = int(input())
lista_numeros = list(map(int,input().split()))
lista_clonada = lista_numeros.copy()
lista_clonada.sort()
for i in range(0,len(lista_numeros)):
        if lista_numeros[i] == lista_clonada[0]:
            menor = i + 1 
            break
print(menor)

