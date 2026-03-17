# Questão 1184 - Abaixo da Diagonal Principal - Nível 2
escolha = input() # Soma ou Media
matriz = [[input() for linhas in range(12)] for colunas in range(12)]
linha_adicionar = 0
soma = 0
elementos_matriz = 0

for coluna in range(0,12):
    for linha in range(0,linha_adicionar):
        elemento = matriz[coluna][linha]
        if elemento[0] != '':
            soma += float(elemento)
            elementos_matriz += 1
    linha_adicionar += 1

if escolha == "S":
    print(f'{soma:.1f}')
else:
    print(f'{soma / elementos_matriz:.1f}')

