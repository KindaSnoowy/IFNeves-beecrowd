# Questão 1185 - Acima da Diagonal Secundária - Nível 2
escolha = input()
matriz = [[input() for linhas in range(12)] for colunas in range(12)]
mudanca_linha = 11
soma = 0
elementos_matriz = 0
for coluna in range(0,11):
    for linha in range(0,mudanca_linha):
        elemento = matriz[coluna][linha]
        if elemento[0] != '':
            soma += float(elemento)
            elementos_matriz += 1            
    mudanca_linha -= 1

if escolha == "S":
    print(f'{soma:.1f}')
else:
    print(f'{soma / elementos_matriz:.1f}')
