# Questão 2936 - Quanta Mandioca? - Nível 1
soma = 225
numeros = [int(input()) for k in range(5)]
for indice, numero in enumerate(numeros):
    k = 0
    match indice:
        case 0:
            k = 300
        case 1:
            k = 1500
        case 2:
            k = 600
        case 3:
            k = 1000
        case 4:
            k = 150
        case _:
            pass
    soma += k * numero
print(soma)

