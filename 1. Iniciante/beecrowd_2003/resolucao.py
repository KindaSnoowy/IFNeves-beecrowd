# Questão 2003 - Domingo de Manhã - Nível 2
def atraso(horario : str) -> int:
    if int(horario[0]) < 7: return 0
    else:
        horas = int(horario[0]) * 60
        minutos = int(horario[2:])
        return horas + minutos - (7 * 60)
while True:
    try:
        horario = input()
        print(f'Atraso maximo: {atraso(horario)}')
    except EOFError:
        break
