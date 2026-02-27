# Questão 2163 - O Despertar da Força - Nível 4
linhas, colunas = map(int,input().split())
matriz = [[int(k) for k in input().split()] for i in range(linhas)]

posicao = (['0','0'])
for linha in range(1,linhas-1):
    for coluna in range(1,colunas-1):
        elemento = matriz[linha][coluna]
        if elemento == 42:
            try:
                if matriz[linha+1][coluna] == matriz[linha-1][coluna] == matriz[linha][coluna+1] == matriz[linha][coluna-1] == matriz[linha+1][coluna+1] == matriz[linha+1][coluna-1] == matriz[linha-1][coluna+1] == matriz[linha-1][coluna-1] == 7:
                  posicao[0], posicao[1] = str(linha+1), str(coluna+1)
            except IndexError:
                pass
        else:
            continue

print(f"{' '.join(posicao)}")
