# Questão 1848 - Corvo Contador - Nível 3
c = 0
soma = 0
while c < 3:
    acao = input()
    if acao == 'caw caw':
        print(soma)
        c += 1
        soma = 0
        continue 
    texto = ''
    for i in range(0,len(acao)):
        if acao[i] == '*':
            texto += '1'
        else:
            texto += '0'

    soma += int(texto, base=2)
