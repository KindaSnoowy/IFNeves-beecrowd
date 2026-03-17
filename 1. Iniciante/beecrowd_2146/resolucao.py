# Questão 2146 - Senha - Nível 1
while True:
    try:
        print(numero := int(input()) - 1)
    except EOFError:
        break
