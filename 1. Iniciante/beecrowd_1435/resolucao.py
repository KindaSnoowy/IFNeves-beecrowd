# Questão 1435 - Matriz Quadrada I - Nível 2
while True:
    numero = int(input())
    if numero == 0:
        break 
    
    for linha in range(0,numero):
        for coluna in range(0,numero):
            
            #verifica se ta mais proximo da esquerda ou direita
            if (numero - linha - 1) > linha: 
                distanciaLinha = linha 
            else: 
                distanciaLinha = numero - linha -1
            
            # verifica se ta mais proximo em cima ou embaixo    
            if (numero - coluna -1) > coluna:
                distanciaColuna = coluna 
            else:
                distanciaColuna = numero - coluna-1
            
            #verificar a menor distancia
            if (distanciaColuna < distanciaLinha):
                distancia = distanciaColuna
            else:
                distancia = distanciaLinha

            print("%3d" %(distancia+1), end='')
            if coluna != numero-1:
                print(end=" ")
        print()
    print()
# Muito obrigado ComputaçãoLivre da UFV
#por fazer eu entender a questão
