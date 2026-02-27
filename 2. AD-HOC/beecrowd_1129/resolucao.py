# Questão 1129 - Leitura Ótica - Nível 1
def verificar_resposta(cores: list) -> str:
    alternativa_marcada = []
    for i, n in enumerate(cores):
        if n <= 127:
            alternativa_marcada.append(i)

    if len(alternativa_marcada) > 1 or not alternativa_marcada:
        resposta = "*"
    else:
        letra = alternativa_marcada[0] + 1
        match letra:
            case 1:
                resposta = "A"
            case 2:
                resposta = "B"
            case 3:
                resposta = "C"
            case 4:
                resposta = "D"
            case 5:
                resposta = "E"
            case _:
                pass
    return resposta


while True:
    casos_teste = int(input())
    if casos_teste == 0:
        break

    for i in range(0, casos_teste):
        cor_alternativas = [int(k) for k in input().split()]
        print(verificar_resposta(cor_alternativas))

