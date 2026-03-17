# Questão 2167 - Falha do Motor - Nível 2
def verificar_queda(quantidade,motores):
    for i in range(0,quantidade - 1):
        if motores[i+1] < motores[i]:
            return i+2
    return 0

quantidade_motor = int(input())
motores = [int(k) for k in input().split()]
print(verificar_queda(quantidade_motor,motores))
#por isso que eu não uso windows
