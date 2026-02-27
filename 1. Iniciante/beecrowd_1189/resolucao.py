# Questão 1189 - Área Esquerda - Nível 2
escolha = input()
matriz = [[input() for linha in range(12)] for coluna in range(12)]

soma = 0
i = 0
elementos_matriz = 0

for coluna in range(1,11): # repete 9 vezes
    for linha in range(0,1+i): 
        elemento = matriz[coluna][linha]
        if elemento[0] != '':
            soma += float(elemento)
            elementos_matriz += 1
    if coluna < 5:
        i += 1
    elif coluna > 5:
        i -= 1

if escolha == 'S':
    print(f'{soma:.1f}')
else:
    print(f'{soma / elementos_matriz:.1f}')
