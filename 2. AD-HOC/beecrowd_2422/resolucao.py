# Questão 2422 - Soma das Casas - Nível 6
def busca_binaria(numero_buscado, lista):
    esquerda = 0
    direita = len(lista) - 1

    while esquerda <= direita:
        meio = (esquerda + direita) // 2

        if lista[meio] == numero_buscado:
            return meio
        elif lista[meio] < numero_buscado:
            esquerda = meio + 1
        else:
            direita = meio - 1
    return False


quantidade_casas = int(input())
lista_casas = [int(input()) for k in range(quantidade_casas)]
soma = int(input())

for numero_base in lista_casas:
    comparador = soma - numero_base
    if busca_binaria(comparador, lista_casas):
        print(numero_base, comparador)
        break
