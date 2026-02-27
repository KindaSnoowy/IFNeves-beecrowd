# Questão 1028 - Figurinhas - Nível 3
casos_teste = int(input())
for caso in range(casos_teste):
    figurinhas = list(map(int,input().split()))
    numerador, denominador = max(figurinhas), min(figurinhas)
    while True:
        if denominador == 0:
            break 
        resto = numerador % denominador 
        numerador = denominador 
        denominador = resto
    print(numerador)
