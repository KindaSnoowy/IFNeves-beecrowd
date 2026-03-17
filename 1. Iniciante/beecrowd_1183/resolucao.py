# Questão 1183 - Acima da Diagonal Principal - Nível 4
escolha = input() # Soma ou Media
matriz = [[input() for linhas in range(12)] for colunas in range(12)]
soma = 0
pulo_linha = 0
quantidade_elementos = 0

for coluna in range(0,11):
    for linha in range(1 + pulo_linha,12):
        elemento = matriz[coluna][linha]
        if elemento[0] != '':
            soma += float(elemento)
            quantidade_elementos +=1
    pulo_linha +=1

if escolha == "S":
    print(f'{soma:.1f}')
else:
    print(f'{soma / quantidade_elementos :.1f}')
