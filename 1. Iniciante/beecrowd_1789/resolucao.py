# Questão 1789 - A Corrida de Lesmas - Nível 3
def pegar_maior (lista : list) -> int:
    lista.sort(reverse = True)
    return lista[0]


def tipo_velocidades(velocidade):
    if velocidade >= 20:
        return 3
    elif 20 > velocidade >= 10:
        return 2
    else:
        return 1
        
        
while True:
    try:
        quantidade_lesmas = int(input())
        velocidade_lesmas = list(map(int,input().split()))
        maior = pegar_maior(velocidade_lesmas)
        print(tipo_velocidades(maior))
    except EOFError:
        break
