# Questão 1534 - Matriz 123 - Nível 1
while True:
    try:
        numero = int(input())
        ponteiro_esquerdo = 0
        ponteiro_direito = numero - 1

        for coluna in range(0,numero):
            resposta = ''
            for linha in range(0,numero):
                if linha == ponteiro_direito: resposta += '2'
                elif linha == ponteiro_esquerdo: resposta += '1'
                else: resposta += '3'
            ponteiro_esquerdo += 1
            ponteiro_direito -= 1
            print(resposta)



    except EOFError:
        break 
