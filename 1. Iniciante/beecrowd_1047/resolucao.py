# Questão 1047 - Tempo de Jogo com Minutos - Nível 9
hora_inicio , minuto_inicio , hora_final , minuto_final = map(int , input().split())

total_inicio = hora_inicio * 60 + minuto_inicio
total_final = hora_final * 60 + minuto_final


if total_final > total_inicio:
  diferenca = total_final - total_inicio
  horas = diferenca // 60
  minutos = diferenca % 60
elif total_final < total_inicio:
  diferenca = ((24 * 60) - total_inicio) + total_final
  horas = diferenca // 60
  minutos = diferenca % 60
else:
  horas = 24
  minutos = 0 
print(f"O JOGO DUROU {horas} HORA(S) E {minutos} MINUTO(S)")
