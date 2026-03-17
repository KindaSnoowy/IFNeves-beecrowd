# Questão 2310 - Voleibol - Nível 2
quantidade_jogadores = int(input())

tentativas = []
sucesso = []
for _ in range(0, quantidade_jogadores):
    nome = input()
    tentativas.append(list(map(int, input().split())))
    sucesso.append(list(map(int, input().split())))

for estatistica in range(0, 3):
    soma_tentativas, soma_sucesso = 0, 0
    for jogador in range(0, quantidade_jogadores):
        soma_tentativas += tentativas[jogador][estatistica]
        soma_sucesso += sucesso[jogador][estatistica]
    if soma_tentativas != 0:
        porcentagem = f"{(soma_sucesso * 100) / soma_tentativas:.2f} %."
    else:
        porcentagem = "00.00 %."
    if estatistica == 0:
        resposta = "Pontos de Saque: "
    elif estatistica == 1:
        resposta = "Pontos de Bloqueio: "
    else:
        resposta = "Pontos de Ataque: "
    print(resposta + porcentagem)

