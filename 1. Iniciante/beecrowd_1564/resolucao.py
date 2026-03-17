# Questão 1564 - Vai Ter Copa? - Nível 2
try:
    while True:
        resposta = "vai ter"
        numero = int(input())
        if int(numero) == 0:
            resposta +=' copa!'
        else:
            resposta +=' duas!'
        print(resposta)
except EOFError:
    pass
