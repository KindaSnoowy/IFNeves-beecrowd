# Questão 1026 - Carrega ou não Carrega? - Nível 5
while True:
    try:
        numero1 , numero2 = map(int,input().split())
        print(numero1 ^ numero2)
    except:
        break
