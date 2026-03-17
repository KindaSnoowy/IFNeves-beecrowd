# Questão 3488 - Binary/Hexadecimal Number Systems - Nível 1
def isPowerOfTwo(numero : int) -> bool:
    numero_binario = str(bin(numero))
    bit_ativado = 0
    for _ in range(2,len(numero_binario)):
        if bit_ativado > 1: break
        if numero_binario[_] == '1': bit_ativado += 1
    if numero <= 0 or bit_ativado == 2: return 'false'
    else: return 'true'


n = int(input())
print(isPowerOfTwo(n))

