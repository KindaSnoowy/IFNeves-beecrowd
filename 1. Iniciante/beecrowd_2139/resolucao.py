# Questão 2139 - Natal de Pedrinho - Nível 2
meses = {1: 31,
         2: 29,
         3: 31,
         4: 30,
         5: 31,
         6: 30,
         7: 31,
         8: 31,
         9: 30,
         10: 31,
         11: 30,
         12: 31}
def mapa_calendario(dia,mes):
    total = dia
    for i in range(1,mes):
        total += meses[i]
    return total

while True:
    try:
        mes, dia = map(int,input().split())
        natal = mapa_calendario(25,12)
        dia_atual = mapa_calendario(dia,mes)
        if natal - dia_atual == 0:
            resposta = 'E natal!'
        elif natal - dia_atual == 1:
            resposta = 'E vespera de natal!'
        elif natal - dia_atual < 0:
            resposta = 'Ja passou!'
        else:
            resposta = f'Faltam {natal - dia_atual} dias para o natal!'
        print(resposta)
    except EOFError:
        break
