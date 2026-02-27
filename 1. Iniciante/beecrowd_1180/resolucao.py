# Questão 1180 - Menor e Posição - Nível 3
n = int(input())
lista = list(map(int,input().split()))
print(f'''Menor valor: {min(lista)}
Posicao: {lista.index(min(lista))}''')
