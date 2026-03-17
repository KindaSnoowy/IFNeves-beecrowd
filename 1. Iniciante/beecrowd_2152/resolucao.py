# Questão 2152 - Pepe, Já Tirei a Vela! - Nível 1
def adicionar_zero(texto):
    if len(texto) == 1:
        texto = '0' + texto
    return texto
testes = int(input())
for _ in range(0,testes):
    hora, minuto, ocorrencia = input().split()
    hora, minuto = adicionar_zero(hora) , adicionar_zero(minuto)
    resposta = f'{hora}:{minuto} - '
    if ocorrencia == '1':
        resposta += 'A porta abriu!'
    else: resposta += 'A porta fechou!'
    print(resposta)
