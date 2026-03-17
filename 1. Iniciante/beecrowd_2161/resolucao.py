# Questão 2161 - Raiz Quadrada de 10 - Nível 1
def repitir_aproximacao(passos):
    if passos == 0:
        return 0
    elif passos == 1:
        return 1 / 6
    return 1 / (6 + repitir_aproximacao(passos - 1))


numero = int(input())
print(f"{3 + repitir_aproximacao(numero):.10f}")
