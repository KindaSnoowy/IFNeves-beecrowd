# Questão 1958 - Notação Científica - Nível 4
def expoente_positivo(numero_grande : float):
    i = 0 
    while abs(numero_grande) > 10:
        numero_grande /= 10
        i += 1
    if i < 10: i = f'+0{i}'
    else: i = f'+{i}'
    return numero_grande, i

def expoente_negativo(numero_pequeno: float):
    i = 0
    while abs(numero_pequeno) < 1:
        numero_pequeno *= 10
        i -= 1
    if abs(i) < 10: i = f'-0{abs(i)}'
    else: i = f'-{abs(i)}'
    return numero_pequeno, i 

def notacao_cientifica(numero : float) -> str:
    if abs(numero) > 10: 
        resposta, expoente = expoente_positivo(numero)
    elif numero < 1 and numero != 0:
        resposta, expoente = expoente_negativo(numero)
    else:
        resposta = numero
        expoente = '+00'
    verificar = f'{resposta:.4f}'
    if resposta >= 0 and verificar[0] != '-':
        print(f'+{resposta:.4f}E{expoente}')
    else:
        print(f'{resposta:.4f}E{expoente}')
numero = float(input())
notacao_cientifica(numero)
