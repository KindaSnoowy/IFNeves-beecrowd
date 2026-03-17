# Questão 1973 - Jornada nas Estrelas - Nível 7
import sys
def sum(lista : list) -> int:
    soma = 0
    for l in lista:
        if l > 0: soma += l 
    return soma 


def elemento_modificado(lista_modificada,lista_original : list) -> int:
    elemento = 0
    for e in range(0,len(lista_original)):
        if lista_modificada[e] == lista_original[e]: elemento += 1
    return elemento 

def main() -> None:
    quantidade_estrelas = int(sys.stdin.readline())
    estrelas = [int(k) for k in sys.stdin.readline().split()]
    estrelas_copia = estrelas.copy()
    i = 0
    while i < quantidade_estrelas:
        if i < 0: break

        estrelas[i] -= 1
        if (estrelas[i] + 1) % 2 != 0:
            i += 1
        else:
            i -= 1

    n = elemento_modificado(estrelas,estrelas_copia)
    soma = sum(estrelas)

    print(quantidade_estrelas - n, soma)

if __name__ == '__main__':
    main()
