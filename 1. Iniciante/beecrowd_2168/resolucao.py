# Questão 2168 - Crepúsculo em Portland - Nível 1
n = int(input())
matriz = [[int(_) for _ in input().split()] for _ in range(n + 1)]

for linha in range(n):
    resposta = ""
    for coluna in range(n):
        quadrante1 = matriz[linha][coluna]
        quadrante2 = matriz[linha][coluna + 1]
        quadrante3 = matriz[linha + 1][coluna]
        quadrante4 = matriz[linha + 1][coluna + 1]

        if quadrante1 + quadrante2 + quadrante3 + quadrante4 >= 2:
            resposta += "S"
        else:
            resposta += "U"
    print(resposta)

