# Questão 1847 - Bem - Nível 4
def variacao_temperatura(dia1,dia2,dia3):
    if dia1 > dia2:
        delta1 = dia1 - dia2 
        delta2 = dia2 - dia3 
    elif dia1 < dia2:
        delta1 = dia2 - dia1
        delta2 = dia3 - dia2
    return delta1 , delta2 


def humor_cidadaos(dia1,dia2,dia3):
    if dia1 != dia2:
        delta1 , delta2 = variacao_temperatura(dia1,dia2,dia3)  

    if dia1 > dia2 <= dia3:
        resposta = ':)'
    if dia1 < dia2 >= dia3:
        resposta = ':('
    if dia1 < dia2 and (delta2  
                        < delta1):
        resposta = ':('
    if dia1 < dia2 and (delta2 
                        >= delta1):
        resposta = ':)'
    if dia1 > dia2 > dia3 and (delta2
                                 < delta1):
        resposta = ':)'
    if dia1 > dia2 > dia3 and (delta2
                                 >= delta1):
        resposta = ':('
    if dia1 == dia2 and dia3 > dia2:
        resposta = ':)'
    if dia1 == dia2 and dia3 <= dia2:
        resposta = ':('
    
    return resposta 


dia1,dia2,dia3 = map(int,input().split())
resultado = humor_cidadaos(dia1,dia2,dia3)
print(resultado)
