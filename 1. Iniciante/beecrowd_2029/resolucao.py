# Questão 2029 - Reservatório de Mel - Nível 1
while True:
    try:
        volume = float(input())
        raio = float(input()) / 2
        altura = volume / (3.14 * (raio ** 2))
        area = 3.14 * (raio ** 2)
        print(f'ALTURA = {altura:.2f}')
        print(f'AREA = {area:.2f}')
    except EOFError:
        break
