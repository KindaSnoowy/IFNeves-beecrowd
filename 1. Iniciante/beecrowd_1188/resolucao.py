# Questão 1188 - Área Inferior - Nível 1
escolha = input()
matriz = [[input() for linha in range(12)] for coluna in range(12)]

soma = 0
i = -1
elementos_matriz = 0

for coluna in range(7,12): # repete 5 vezez
    i +=1
    for linha in range(5-i,7+i): # i <= 4
        elemento = matriz[coluna][linha]
        if elemento[0] != '':
            soma += float(elemento)
            elementos_matriz += 1

if escolha == 'S':
    print(f'{soma:.1f}')
else:
    print(f'{soma / elementos_matriz:.1f}')
