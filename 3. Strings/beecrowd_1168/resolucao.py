# Questão 1168 - LED - Nível 3
numeros = [6,2,5,5,4,5,6,3,7,6]
testes = int(input())
for teste in range(0,testes):
    soma = 0
    leds = input()
    for led in range(0,len(leds)):
        soma += numeros[int(leds[led])]
    print(f'{soma} leds')
