# Questão 1914 - De Quem é a Vez? - Nível 2
casos_teste = int(input())
for caso in range(0,casos_teste):
    crianca1 , escolha1 , crianca2 , escolha2 = input().split()
    numero_crianca1 , numero_crianca2 = map(int,input().split())
    if (numero_crianca1 + numero_crianca2) % 2 == 0:
        resposta = 'PAR'
    else:
        resposta = 'IMPAR'
    
    if escolha1 == resposta: print(crianca1)
    elif escolha2 == resposta: print(crianca2)

