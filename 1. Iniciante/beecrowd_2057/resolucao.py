# Questão 2057 - Fuso Horário - Nível 2
saida, tempo_viagem, fuso_horario = map(int,input().split())
if saida == 0: 
    saida += 24
resposta = saida + tempo_viagem + fuso_horario
if resposta > 24: resposta -= 24

print(f'{resposta}' if resposta != 24 else 0)
