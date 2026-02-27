# Questão 1186 - Abaixo da Diagonal Secundária - Nível 3
escolha = input()
matriz = [[input() for linha in range(12)] for coluna in range(12)]
soma = 0 
pular_linha = 0
elementos_matriz = 0
for coluna in range(0,12):
    for linha in range(11,11 - pular_linha ,-1):
        elemento = matriz[coluna][linha]
        if elemento[0] != '':
            soma += float(elemento)
            elementos_matriz += 1
    pular_linha += 1
        
if escolha == 'S':
    print(f'{soma:.1f}')
else:
    print(f'{soma / elementos_matriz :.1f}')
