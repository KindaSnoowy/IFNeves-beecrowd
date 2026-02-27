# Questão 1182 - Coluna na Matriz - Nível 2
coluna = int(input())
letra = input() #S ou M
numeros = [[input() for linhas in range(12)] for colunas in range(12)]

soma = 0
for i in range(0,12):
    numero = numeros[i][coluna]
    if numero[0] != "*":
        soma += float(numero)
if letra == "S":
    print(f'{soma:.1f}')
else:
    print(f'{soma / 12:.1f}')
