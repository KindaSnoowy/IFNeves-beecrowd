# Questão 1187 - Área Superior - Nível 3
escolha = input()
matriz = [[input() for linha in range(12)] for coluna in range(12)]
soma = 0
i = 0
elementos_matriz = 0
for coluna in range(0,5):
    if i == 5:
        i -= 1
    for linha in range(1+i,11-i):
        elemento = matriz[coluna][linha]
        if elemento[0] != '':
            soma += float(elemento)
            elementos_matriz += 1
    i +=1

if escolha == 'S':
    print(f'{soma:.1f}')
else:
    print(f'{soma / elementos_matriz:.1f}')
