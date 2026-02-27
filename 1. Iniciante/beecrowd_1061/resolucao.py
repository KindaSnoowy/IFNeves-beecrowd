# Questão 1061 - Tempo de um Evento - Nível 3
informacao = [input() for i in range(4)]
a , b , c , d = informacao[0] , informacao [1] , informacao [2] , informacao[3]

dia_inicial = a
dia_final = b
tempo_inicial = c
tempo_final = d

def pegar_segundos_do_dia(valor1):
  valortotal = int(valor1[4:])
  return valortotal * (24 * 60 * 60)
def pegar_segundos_do_horario(valor1):
  horas = int(valor1[0:2]) * 3600
  minutos = int(valor1[5:7]) * 60
  segundos = int(valor1[10:12])
  valor1 = horas + minutos + segundos 
  return valor1
def resposta_definitiva(valor1 , valor2):
  tempo_restante = valor2 - valor1
  dias = tempo_restante // (86400)
  horas = (tempo_restante % (24 * 60 * 60)) // (60 * 60)
  minutos = ((tempo_restante % (24 * 60 * 60)) % (60 * 60)) // 60
  segundos = ((tempo_restante % (24 * 60 * 60)) % (60 * 60)) % 60
  print(f'''{dias} dia(s)
{horas} hora(s)
{minutos} minuto(s)
{segundos} segundo(s)''')

tempo_inicial = pegar_segundos_do_dia(a) + pegar_segundos_do_horario(b)
tempo_final = pegar_segundos_do_dia(c) + pegar_segundos_do_horario(d)

resposta_definitiva(tempo_inicial,tempo_final)
