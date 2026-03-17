# Questão 2493 - Jogo do Operador - Nível 6
while True:
    try:
        expressoes = int(input())
        calculos = [input() for _ in range(expressoes)]
        nomes = ["" for _ in range(expressoes)]

        nome_na_lista = 0
        for i in range(expressoes):
            nome, index, token = input().split()
            calculo = calculos[int(index) - 1].split()

            numero1 = int(calculo[0])
            numero2 = int(calculo[1].split("=")[0])
            igualdade = int(calculo[1].split("=")[1])

            if numero1 + numero2 == igualdade:
                token_esperado = "+"
            elif numero1 - numero2 == igualdade:
                token_esperado = "-"
            elif numero1 * numero2 == igualdade:
                token_esperado = "*"
            else:
                token_esperado = "I"

            if token != token_esperado:
                nomes[i] = nome
                nome_na_lista += 1

        nomes.sort()
        if nome_na_lista == 0:
            resposta = "You Shall All Pass!"
        elif nome_na_lista == expressoes:
            resposta = "None Shall Pass!"
        else:
            resposta = " ".join([nome for nome in nomes if nome != ""])

        print(resposta)
    except EOFError:
        break

