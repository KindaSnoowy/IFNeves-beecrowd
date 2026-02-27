# Questão 1190 - Área Direita - Nível 1
escolha = input()
matriz = [[input() for linhas in range(12)] for colunas in range(12)]

i = 0
elementos_matriz = 0
soma = 0

for coluna in range(0,11):
    for linha in range(11,11 - i,-1): # i <= 5
        elemento = matriz[coluna][linha]
        if elemento[0] != ' ':
            soma += float(elemento)
            elementos_matriz +=1
    if coluna < 5:
        i += 1
    elif coluna > 5:
        i -= 1

if escolha == 'S':
    print(f'{soma:.1f}')
else:
    print(f'{soma / elementos_matriz:.1f}')
