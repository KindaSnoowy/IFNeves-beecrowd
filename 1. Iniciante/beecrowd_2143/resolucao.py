# Questão 2143 - A Volta do Radar - Nível 3
while True:
    testes = int(input())
    if testes == 0: break
    for teste in range(0,testes):
        numero = int(input())
        if numero % 2 == 0: resposta = 2 * numero - 2
        else: resposta = 2 * numero - 1
        print(resposta)
