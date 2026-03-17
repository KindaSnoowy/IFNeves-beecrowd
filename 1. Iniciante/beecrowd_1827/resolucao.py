# Questão 1827 - Matriz Quadrada IV - Nível 1
while True:
    try:
        numero = int(input())
        meio = numero // 2
        parte_interna = numero // 3
        ponteiro_esquerdo = 0
        ponteiro_direito = numero - 1
        alcance_inteiro = range(0,0)

        for coluna in range(0,numero):
            resposta = ''
            if coluna == parte_interna:
                alcance_inteiro = range(ponteiro_esquerdo,ponteiro_direito + 1)

            for linha in range(0,numero):
                if linha == meio and coluna == meio: resposta += '4'
                elif coluna in alcance_inteiro and linha in alcance_inteiro:
                    resposta += '1'
                    continue
                elif linha == ponteiro_esquerdo: resposta += '2'
                elif linha == ponteiro_direito: resposta += '3'
                else: resposta += '0'

            print(resposta)
            ponteiro_esquerdo += 1
            ponteiro_direito -= 1
        print()

    except EOFError:
        break
