# Questão 1478 - Matriz Quadrada II - Nível 1
while True:
    numero = int(input())
    if numero == 0: break 
    
    constante = 0
    for coluna in range(1,numero+1):
        resposta = ''
        
        for linha in range(1,numero+1):
            if coluna == 1 or linha == 1:
                cedula = linha + constante
                primeiro_elemento = linha + constante
                i = 1


            elif coluna != 1 and linha > constante:
                cedula = linha - constante
            elif coluna != 1 and linha <= constante:
                cedula = primeiro_elemento - i
                i +=1
            
            if linha == 1:
                resposta += f'%3d' % cedula
            else:
                resposta += f'%4d' % cedula
        constante +=1
        print(resposta)
    print()
