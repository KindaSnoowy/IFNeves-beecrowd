# Questão 2028 - Sequência de Sequência - Nível 5
i = 1
while True:
    resposta = ''
    try:
        numero = int(input())
        for p in range(0,numero + 1):
            if p != 0:
                resposta += str(f'{p} ' * p)
            else:
                resposta += '0 '
        numbers = len(resposta.split())
        if numbers == 1: texto = 'numero'
        else: texto = 'numeros'
        print(f'Caso {i}: {numbers} {texto}')
        print(f'{resposta[:-1]}\n')

        i += 1
    except EOFError:
        break
