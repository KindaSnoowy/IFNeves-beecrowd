# Questão 1181 - Linha na Matriz - Nível 3
linha = int(input())
letra = input() #S ou M
numeros = [[input() for linhas in range(12)] for coluna in range(12)]
linha_escolhida = numeros[linha]

soma = 0
for i in range(0,12):
    soma += int(linha_escolhida[i])
if letra == "S":
    print(soma)
else:
    print(soma / 12)
