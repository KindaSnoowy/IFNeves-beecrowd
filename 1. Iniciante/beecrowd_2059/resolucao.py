# Questão 2059 - Ímpar, Par ou Roubo - Nível 2
p, j1, j2, r, a = map(int,input().split())
jogador1 = {'escolha': None}
jogador2 = {'escolha': None}

if p == 1:
    jogador1['escolha'] = 0
    jogador2['escolha']= 1
else:
    jogador1['escolha'] = 1
    jogador2['escolha'] = 0
match r , a:
    case 0 , 0:
        resultado = (j1 + j2) % 2 
        if jogador1['escolha'] == resultado: resposta = 'Jogador 1'
        else: jogador2['venceu'] = resposta = 'Jogador 2'
    case 0 , 1:
        resposta = 'Jogador 1'
    case 1 , 0:
        resposta = 'Jogador 1'
    case 1 , 1:
        resposta = 'Jogador 2'

print(f'{resposta} ganha!')
