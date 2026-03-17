# Questão 1557 - Matriz Quadrada III - Nível 1
while True:
    numero = int(input())
    if numero == 0: break 
    
    i = 0
    matriz = []
     
    for coluna in range(0,numero):
        resposta = []
        for linha in range(0,numero):
            resposta.append(2 ** (linha + i))
        matriz.append(resposta)
        i += 1 
    
    justificacao = len(str(max(max(matriz)))) + 1
    
    for elementos in matriz:
        resposta = ''
        for elemento in range(0,len(elementos)):
            i = 0
            if elemento == 0: i -= 1
            resposta += str(elementos[elemento]).rjust(justificacao + i) 
        print(resposta)
    print()
