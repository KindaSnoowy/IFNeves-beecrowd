# Questão 2166 - Raiz Quadrada de 2 - Nível 1
def aproximar_raiz(passos):
    if passos == 0:
        return 0
    if passos == 1:
        return 1 / 2
    return 1 / (2 + aproximar_raiz(passos - 1))


numero = int(input())
print(f'{1 + aproximar_raiz(numero):.10f}')
